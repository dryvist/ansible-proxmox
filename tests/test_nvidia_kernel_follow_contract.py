"""The driver role never chooses a kernel or resets a limit it does not own; the old upgrade refuses GPU nodes first."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DRIVER = ROOT / "roles/nvidia_driver"
UPGRADE = ROOT / "roles/pve_upgrade/tasks"


def test_driver_role_follows_the_running_kernel() -> None:
    tasks = "".join(path.read_text() for path in (DRIVER / "tasks").glob("*.yml"))
    assert "proxmox-boot-tool" not in tasks
    defaults = yaml.safe_load((DRIVER / "defaults/main.yml").read_text())
    assert defaults["nvidia_driver_kernel_version"] == "{{ ansible_kernel }}"


def test_no_declared_cap_leaves_the_live_limit_alone() -> None:
    tasks = yaml.safe_load((DRIVER / "tasks/power_limit.yml").read_text())
    uncapped = [task for task in tasks if "nvidia_driver_power_limit_w is none" in task["when"]]
    assert len(uncapped) == 1
    assert "nvidia-smi" not in yaml.dump(uncapped)


def test_old_upgrade_refuses_gpu_nodes_before_any_change() -> None:
    refusal = yaml.safe_load((UPGRADE / "refuse_gpu.yml").read_text())
    assert refusal[0]["ansible.builtin.assert"]["that"] == "not (nvidia_driver_enabled | default(false) | bool)"
    assert yaml.safe_load((UPGRADE / "main.yml").read_text())[0]["ansible.builtin.import_tasks"] == "refuse_gpu.yml"
    play = yaml.safe_load((ROOT / "playbooks/upgrade.yml").read_text())[-1]
    assert {"name": "pve_upgrade", "tasks_from": "refuse_gpu"} in [
        task.get("ansible.builtin.include_role") for task in play["pre_tasks"]
    ]
