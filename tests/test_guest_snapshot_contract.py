"""Contract checks for the guest snapshot playbook."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
PLAYBOOK = ROOT / "playbooks" / "guest-snapshot.yml"

MODULE_KEYS = (
    "ansible.builtin.shell",
    "ansible.builtin.command",
    "ansible.builtin.script",
    "community.proxmox.proxmox_snap",
    "community.proxmox.proxmox_snap_info",
)


def _plays() -> list[dict]:
    return [play for play in yaml.safe_load(PLAYBOOK.read_text()) if "hosts" in play]


def _tasks(play: dict) -> list[dict]:
    result = []
    for task in play.get("tasks", []):
        result.append(task)
        for section in ("block", "rescue", "always"):
            result.extend(_tasks({"tasks": task.get(section, [])}))
    return result


def _module_tasks(play: dict) -> dict[str, dict]:
    return {
        key: task[key]
        for task in _tasks(play)
        for key in task
        if key in MODULE_KEYS
    }


def test_runs_on_localhost_without_facts() -> None:
    plays = _plays()
    assert [play["hosts"] for play in plays] == ["localhost"]
    assert plays[0].get("connection") == "local"
    assert plays[0].get("gather_facts") is False


def test_request_gate_is_the_first_task_and_fails_closed() -> None:
    gate_task = _plays()[0]["tasks"][0]
    assert "ansible.builtin.assert" in gate_task
    gate = gate_task["ansible.builtin.assert"]
    assert "pve_guest_snapshot_vmid | default('') | string is match('^[0-9]+$')" in gate["that"]
    assert "(pve_guest_snapshot_name | default('')) | string | trim | length > 0" in gate["that"]
    assert "pve_guest_snapshot_state | default('present') in ['present', 'absent']" in gate["that"]


def test_no_shell_command_or_script_task_exists() -> None:
    for key in _module_tasks(_plays()[0]):
        assert key not in ("ansible.builtin.shell", "ansible.builtin.command", "ansible.builtin.script")


def test_only_the_maintained_module_acts_and_defaults_to_present() -> None:
    module_tasks = _module_tasks(_plays()[0])
    acting = {key for key in module_tasks if key != "community.proxmox.proxmox_snap_info"}
    assert acting == {"community.proxmox.proxmox_snap"}
    snap = module_tasks["community.proxmox.proxmox_snap"]
    # Deletion happens only when the run explicitly resolves state to absent.
    assert snap["state"] == "{{ pve_guest_snapshot_state | default('present') }}"
    assert snap["vmid"] == "{{ pve_guest_snapshot_vmid | int }}"
    assert snap["snapname"] == "{{ pve_guest_snapshot_name | trim }}"
    assert snap["description"] == "{{ pve_guest_snapshot_description | default('') }}"
    assert snap["vmstate"] == "{{ pve_guest_snapshot_vmstate | default(false) | bool }}"


def test_api_connection_reads_the_house_environment() -> None:
    text = PLAYBOOK.read_text()
    for env_var in (
        "PROXMOX_VE_HOSTNAME",
        "PROXMOX_VE_USERNAME",
        "PROXMOX_VE_TOKEN_ID",
        "PROXMOX_VE_TOKEN_SECRET",
        "PROXMOX_VE_INSECURE",
    ):
        assert f"lookup('env', '{env_var}')" in text
    snap = _module_tasks(_plays()[0])["community.proxmox.proxmox_snap"]
    for arg in ("api_host", "api_user", "api_token_id", "api_token_secret", "validate_certs"):
        assert arg in snap
    # The only credential-adjacent literal allowed is the API user realm
    # default shared with roles/pve_cluster/defaults/main.yml; no host
    # name, address, token or token id literal may enter this playbook.
    assert "root@pam" in text


def test_tasks_passing_the_token_are_no_log() -> None:
    for task in _tasks(_plays()[0]):
        if any(key.startswith("community.proxmox.") for key in task):
            assert task.get("no_log") is True


def test_readback_asserts_the_snapshot_only_for_present_runs() -> None:
    info = _module_tasks(_plays()[0])["community.proxmox.proxmox_snap_info"]
    info_task = next(task for task in _tasks(_plays()[0]) if "community.proxmox.proxmox_snap_info" in task)
    assert info_task.get("changed_when") is False
    assert "pve_guest_snapshot_state | default('present') == 'present'" in info_task["when"]
    confirm = next(
        task
        for task in _tasks(_plays()[0])
        if task.get("ansible.builtin.assert")
        and any("pve_guest_snapshot_readback.snapshot.name" in str(condition) for condition in task["ansible.builtin.assert"]["that"])
    )
    assert "pve_guest_snapshot_state | default('present') == 'present'" in confirm["when"]
    # Check mode creates nothing, so neither read-back step may run there.
    assert "not ansible_check_mode" in info_task["when"]
    assert "not ansible_check_mode" in confirm["when"]
