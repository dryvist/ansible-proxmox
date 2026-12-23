"""The tuning file must win over Proxmox's own sysctl file, which switches the bridge filter off."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_tuning_file_sorts_after_the_proxmox_file() -> None:
    defaults = yaml.safe_load((ROOT / "roles/kernel_tuning/defaults/main.yml").read_text())
    assert Path(defaults["kernel_tuning_sysctl_file"]).name > "10-pve.conf"
