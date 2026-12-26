"""Contract checks for the PBS-only pve_backup_jobs target and its node layout."""

import json
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
ROLE = ROOT / "roles/pve_backup_jobs"
DEFAULTS = yaml.safe_load((ROLE / "defaults/main.yml").read_text())
MAIN = yaml.safe_load((ROLE / "tasks/main.yml").read_text())
TASK_TEXT = "\n".join(path.read_text() for path in sorted((ROLE / "tasks").glob("*.yml")))
RECONCILE = (ROLE / "tasks/reconcile.yml").read_text()
INVENTORY = yaml.safe_load((ROOT / "inventory/group_vars/proxmox/01-storage.yml").read_text())
JOBS = INVENTORY["pve_backup_jobs_jobs"]

def walk(tasks):
    for task in tasks:
        yield task
        for section in ("block", "rescue", "always"):
            yield from walk(task.get(section, []))


def task_named(name):
    return next(task for task in walk(MAIN) if task.get("name") == name)


def test_storage_needs_no_api_token_or_proxmoxer():
    tasks = list(walk(MAIN))
    assert not any("community.proxmox.proxmox_storage" in task for task in tasks)
    assert not any("ansible.builtin.uri" in task for task in tasks)
    assert not any(key.startswith("pve_backup_jobs_api_") for key in DEFAULTS)


def test_storage_argv_never_carries_the_secret():
    define = task_named("Define or update the PBS backup target storage")
    argv = define["ansible.builtin.command"]["argv"]
    assert "PBS_TOKEN_SECRET" not in argv
    assert "--password" not in argv
    # server and datastore are fixed after creation, so only create sets them.
    create, update = argv.split("| ternary(")[1].split("],", 1)
    assert "'--server'" in create and "'--datastore'" in create
    assert "--server" not in update and "--datastore" not in update


def test_storage_is_created_disabled_and_enabled_after_the_password():
    tasks = list(walk(MAIN))
    define = task_named("Define or update the PBS backup target storage")
    write = task_named("Write the PBS token secret to the storage password file")
    enable = task_named("Enable the PBS storage once its password file is in place")
    create = define["ansible.builtin.command"]["argv"].split("| ternary(")[1].split("],", 1)[0]
    assert "'--disable', '1'" in create
    assert enable["ansible.builtin.command"]["argv"][-2:] == ["--delete", "disable"]
    assert tasks.index(define) < tasks.index(write) < tasks.index(enable)


def test_password_directory_exists_before_the_write():
    tasks = list(walk(MAIN))
    directory = task_named("Create the PVE storage secrets directory")
    write = task_named("Write the PBS token secret to the storage password file")
    assert directory["ansible.builtin.file"] == {"path": "/etc/pve/priv/storage", "state": "directory", "mode": "0700"}
    assert tasks.index(directory) < tasks.index(write)


def test_secret_goes_to_the_pve_password_file():
    read = task_named("Read the current PBS storage password file")
    write = task_named("Write the PBS token secret to the storage password file")
    path = "/etc/pve/priv/storage/{{ pve_backup_jobs_storage_id }}.pw"
    assert read["ansible.builtin.slurp"]["src"] == path
    command = write["ansible.builtin.command"]
    assert command["argv"] == ["dd", "of=" + path, "status=none"]
    assert command["stdin"] == "{{ pve_backup_jobs_pbs_secret.secret.PBS_TOKEN_SECRET }}"
    assert "PBS_TOKEN_SECRET" in write["when"]
    assert read["no_log"] is True and write["no_log"] is True


def test_no_directory_storage_branch_remains():
    for forbidden in ("dir_options", "is_mountpoint", "prune_backups", "pve_backup_jobs_storage.", "type: dir"):
        assert forbidden not in TASK_TEXT, forbidden
    assert "pve_backup_jobs_storage" not in DEFAULTS


def test_credentials_are_read_from_openbao_on_the_config_host():
    read = next(task for task in walk(MAIN) if "community.hashi_vault.vault_kv2_get" in task)
    assert read["delegate_to"] == "localhost"
    assert read["community.hashi_vault.vault_kv2_get"]["path"] == "{{ pve_backup_jobs_pbs_secret_path }}"
    assert DEFAULTS["pve_backup_jobs_pbs_secret_path"] == "platform/pbs/pve-nodes"
    assert DEFAULTS["pve_backup_jobs_bao_kv_mount"] == "secret"


def test_credential_tasks_are_censored():
    # Leaf tasks only: a block's dump contains its children, so it would match
    # on their credentials and be judged for them.
    credential_tasks = [
        task
        for task in walk(MAIN)
        if "block" not in task
        # An assert only tests field lengths; no_log would hide its fail_msg.
        and "ansible.builtin.assert" not in task
        and (
            any(key.startswith("community.hashi_vault.") for key in task)
            or "PBS_" in yaml.safe_dump(task)
        )
    ]
    assert credential_tasks
    for task in credential_tasks:
        assert task.get("no_log") is True, task.get("name")


def test_declared_jobs_state_enabled_explicitly():
    assert DEFAULTS["pve_backup_jobs_jobs"] == []
    assert "item.enabled | default(false)" in RECONCILE
    assert JOBS
    assert all(isinstance(job["enabled"], bool) for job in JOBS)


def test_exclusions_are_desired_state_names():
    for job in (job for job in JOBS if job.get("exclude_names")):
        assert all(isinstance(name, str) and not name.isdigit() for name in job["exclude_names"])
        assert "vmid" not in job


def test_name_scoped_jobs_select_by_name_only():
    for job in (job for job in JOBS if "names" in job):
        assert job["names"] and all(isinstance(name, str) and not name.isdigit() for name in job["names"])
        assert "all" not in job and "pool" not in job and "vmid" not in job
        assert "exclude_names" not in job


def test_retention_is_owned_by_pbs():
    assert DEFAULTS["pve_backup_jobs_default_prune"] == "keep-all=1"
    assert all(job.get("prune", "keep-all=1") == "keep-all=1" for job in JOBS)


def test_each_job_selects_one_scope_on_one_node():
    backup = INVENTORY["pve_backup_jobs_pbs_node"]
    nodes = [job["node"] for job in JOBS if "node" in job]
    assert all("," not in node for node in nodes)
    # The role excludes the backup server guest on its node; no job names it.
    assert all("exclude_names" not in job for job in JOBS if job.get("node") == backup)
    assert set(nodes) == {"pve-r540", "pve-r710", "pve-w1700", "pve-w5900"}
    assert len({job["id"] for job in JOBS}) == len(JOBS)
    assert all("pool" not in job for job in JOBS)
    assert all(job.get("all") is True for job in JOBS if "names" not in job and "tags" not in job)
    assert all(job.get("all") is not True for job in JOBS if "names" in job or "tags" in job)
    assert {job["id"]: job["schedule"] for job in JOBS} == {
        "guests-pve-r540": "06:33",
        "guests-pve-r540-stop": "sun..fri 08:37",
        "guests-pve-r540-s3": "14:17",
        "guests-pve-r710": "06:31",
        "guests-pve-r710-docker-host": "14:23",
        "guests-following": "05:17",
        "guests-following-voter": "05:17",
        "guests-pve-w1700": "05:17",
        "guests-pve-w5900": "06:01",
        "guests-pve-w5900-stop": "sun..fri 06:05",
        "guests-pve-w5900-llm": "sun 06:05",
    }


def test_undeclared_vzdump_jobs_are_not_removed():
    assert INVENTORY["pve_backup_jobs_prune_unmanaged"] is False
    assert INVENTORY["pve_backup_jobs_manage"] is True


def test_r540_job_backs_up_its_data_guests():
    job = next(job for job in JOBS if job["id"] == "guests-pve-r540")
    assert job["enabled"] is True
    assert job["all"] is True
    excluded = set(job["exclude_names"])
    assert {"sim-eval", "ai-sandbox-01", "s3"} <= excluded
    # Media and backup-stop-mode guests are excluded by tag, so their names
    # are not listed.
    assert job["exclude_tags"] == ["media", "backup-stop-mode"]
    assert not {
        "plex", "sonarr", "radarr", "lidarr", "audiobookshelf",
        "seerr", "sortarr", "download-vpn",
    } & excluded
    data_guests = {
        "postgres-apps", "postgres-ai-2", "openbao-21", "openbao-02", "langfuse", "clickhouse",
        "qdrant", "hindsight-2", "technitium-dns-2", "llm-router-2",
        "langflow-eval", "dify-eval",
    }
    assert not data_guests & excluded


def test_w1700_job_is_disabled():
    job = next(job for job in JOBS if job["id"] == "guests-pve-w1700")
    assert job["enabled"] is False


def test_stop_mode_guests_are_excluded_from_the_snapshot_job():
    snapshot = next(job for job in JOBS if job["id"] == "guests-pve-w5900")
    stop = next(job for job in JOBS if job["id"] == "guests-pve-w5900-stop")
    assert {"prometheus", "splunk"} <= set(snapshot["exclude_names"])
    assert stop["mode"] == "stop"
    # The stop job selects the tagged guests by tag now, and the snapshot job
    # excludes the same tag, so the split holds without naming anyone twice.
    assert stop["tags"] == ["backup-stop-mode"]
    assert "backup-stop-mode" in snapshot["exclude_tags"]


def test_each_stop_job_pairs_with_its_snapshot_sibling():
    # Every -stop job is the companion to its node's snapshot job: the same
    # node and storage, the sibling's enabled value, and the tag split between
    # the two.
    for stop in (job for job in JOBS if job["id"].endswith("-stop")):
        sibling = next(job for job in JOBS if job["id"] == stop["id"][: -len("-stop")])
        assert stop["mode"] == "stop"
        assert stop["node"] == sibling["node"]
        assert stop["storage"] == sibling["storage"]
        assert stop["enabled"] == sibling["enabled"]
        assert stop.get("tags") == ["backup-stop-mode"]
        assert "backup-stop-mode" in sibling.get("exclude_tags", [])


def test_stop_mode_tag_split():
    # Each enabled node-wide snapshot job keeps the tagged guests out of its
    # snapshot pass; each -stop job selects them by that same tag.
    for job in (job for job in JOBS
                if job["id"].startswith("guests-")
                and (job.get("all") is True or job.get("pool"))
                and job.get("enabled") is True
                and job.get("mode", DEFAULTS["pve_backup_jobs_default_mode"]) == "snapshot"):
        assert "backup-stop-mode" in job.get("exclude_tags", []), job["id"]
    for job in (job for job in JOBS if job["id"].endswith("-stop")):
        assert job.get("tags") == ["backup-stop-mode"], job["id"]


def test_r710_job_selects_its_private_data_tag_and_stops_none():
    job = next(job for job in JOBS if job["id"] == "guests-pve-r710")
    assert job["enabled"] is True
    assert "all" not in job
    assert job.get("mode", DEFAULTS["pve_backup_jobs_default_mode"]) == "snapshot"
    assert job["tags"] == ["backup-data-r710"]
    assert "names" not in job


def test_data_backup_tags_resolve_from_invented_fixture_guests():
    placement = json.loads((ROOT / "tests/guest_placement/tofu_fixture.json").read_text())
    guests = [guest for section in placement.values() for guest in section.values()]

    r710_job = next(job for job in JOBS if job["id"] == "guests-pve-r710")
    r710_guests = [guest for guest in guests if set(guest.get("tags", [])) & set(r710_job["tags"])]
    assert len(r710_guests) == 2
    assert all(guest["node"] == "fixture-node-r710" for guest in r710_guests)
    assert all("backup-stop-mode" not in guest.get("tags", []) for guest in r710_guests)

    following_job = next(job for job in JOBS if job["id"] == "guests-following")
    following_guests = [guest for guest in guests if set(guest.get("tags", [])) & set(following_job["tags"])]
    assert len(following_guests) == 3
    assert {guest["node"] for guest in following_guests} == {"fixture-node-a", "fixture-node-b"}
    assert "node" not in following_job

    mount_guests = [guest for guest in guests if "backup-data-mounts" in guest.get("tags", [])]
    assert len(mount_guests) == 3


def test_name_scoped_jobs_run_on_the_node_of_their_guests():
    placement = json.loads((ROOT / "tests/guest_placement/tofu_fixture.json").read_text())
    guests = {name: guest for section in placement.values() for name, guest in section.items()}
    for job in (job for job in JOBS if "names" in job and "node" in job):
        assert all(guests[name]["node"] == job["node"] for name in job["names"]), job["id"]


def test_runner_guest_has_its_own_enabled_snapshot_job():
    job = next(job for job in JOBS if job["id"] == "guests-pve-r710-docker-host")
    assert job["names"] == ["docker-host"]
    assert job["node"] == "pve-r710"
    assert job["enabled"] is True
    assert job.get("mode", DEFAULTS["pve_backup_jobs_default_mode"]) == "snapshot"
    node_job = next(job for job in JOBS if job["id"] == "guests-pve-r710")
    assert node_job["tags"] == ["backup-data-r710"]


def test_only_one_node_uses_metadata_change_detection():
    assert INVENTORY["pve_backup_jobs_default_pbs_change_detection_mode"] == "legacy"
    for job in JOBS:
        expected = "metadata" if job.get("node") == "pve-r540" else None
        assert job.get("pbs_change_detection_mode") == expected, job["id"]


def test_stop_jobs_never_start_late():
    assert all("lockwait" not in job for job in JOBS if job.get("mode") != "stop")
    assert not [key for key in INVENTORY if "lockwait" in key]
    for job in (job for job in JOBS if job.get("mode") == "stop"):
        hour, minute = map(int, job["schedule"].split()[-1].split(":"))
        latest = hour * 60 + minute + job.get("lockwait", DEFAULTS["pve_backup_jobs_default_lockwait_stop"])
        assert latest <= 11 * 60, job["id"]


def test_no_stop_job_starts_on_the_day_of_the_guest_updates():
    # Saturday. Proxmox's schedule-analyze confirms that both forms leave it out.
    for job in (job for job in JOBS if job.get("mode") == "stop"):
        assert job["schedule"].split()[0] in {"sun..fri", "sun"}, job["id"]


def test_weekly_guest_is_in_no_nightly_job():
    weekly = next(job for job in JOBS if job["id"] == "guests-pve-w5900-llm")
    assert weekly["mode"] == "stop"
    nightly = [job for job in JOBS if job.get("node") == weekly["node"] and job is not weekly]
    assert all(set(weekly["names"]) <= set(job["exclude_names"]) for job in nightly)


def test_object_store_has_its_own_job():
    job = next(job for job in JOBS if job["id"] == "guests-pve-r540-s3")
    assert job["names"] == ["s3"]
    assert job["enabled"] is False
    r540 = next(job for job in JOBS if job["id"] == "guests-pve-r540")
    assert "s3" in r540["exclude_names"]
