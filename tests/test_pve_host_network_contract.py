#!/usr/bin/env python3
"""Pin the host network role's inventory, .link, and bridge contract."""

from pathlib import Path
import re
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]
ROLE = ROOT / "roles/pve_host_network"
MAC_PATTERN = re.compile(r"^(?:[0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}$")
NAME_PATTERN = re.compile(r"^nic[0-9]+$")


def read_yaml(path):
    return yaml.safe_load(path.read_text())


class PveHostNetworkContractTest(unittest.TestCase):
    def test_private_inventory_defaults_are_empty_until_runtime_override(self):
        defaults = read_yaml(ROLE / "defaults/main.yml")
        expected = {
            "pve_host_network_corosync_link1_interface": "",
            "pve_host_network_corosync_link1_address": "",
            "pve_host_network_private_extra_interfaces": [],
        }
        self.assertEqual({key: defaults[key] for key in expected}, expected)
        self.assertIn(
            "# Private inventory supplies these values when the dedicated link is configured.",
            (ROLE / "defaults/main.yml").read_text(),
        )

    def test_empty_private_values_skip_validation_and_rendering(self):
        tasks = read_yaml(ROLE / "tasks/main.yml")
        validation = next(
            task
            for task in tasks
            if task["name"] == "Validate extra routed interface declarations"
        )
        render = next(task for task in tasks if task["name"] == "Render extra routed interfaces")
        remove = next(
            task for task in tasks
            if task["name"] == "Remove extra routed interfaces file when none are declared"
        )
        handler = read_yaml(ROLE / "handlers/main.yml")[1]
        template = (ROLE / "templates/extra-interfaces.j2").read_text()

        self.assertEqual(
            validation["when"],
            "item is not mapping or "
            "(item.name | default('', true) | trim | length > 0) or "
            "(item.address | default('', true) | trim | length > 0)",
        )
        self.assertEqual(
            render["when"],
            "pve_host_network_extra_interfaces | selectattr('name', 'defined') | "
            "selectattr('name') | list | length > 0",
        )
        self.assertEqual(
            remove["when"],
            "pve_host_network_extra_interfaces | selectattr('name', 'defined') | "
            "selectattr('name') | list | length == 0",
        )
        self.assertIn(
            "{% if (extra_interface.name | default('', true) | trim | length > 0)\n"
            "      and (extra_interface.address | default('', true) | trim | length > 0) %}",
            template,
        )
        self.assertIn("item.name | default('', true) | trim | length > 0", handler["when"])

    def test_inventory_supplies_mac_and_stable_name_for_each_pinned_node(self):
        host_vars_root = ROOT / "inventory/host_vars"
        pinned = []
        for path in sorted(host_vars_root.rglob("*.yml")):
            values = read_yaml(path) or {}
            if {"pve_host_network_uplink", "pve_host_network_uplink_mac"} <= set(values):
                pinned.append(values)

        self.assertEqual(len(pinned), 4)
        for values in pinned:
            with self.subTest():
                self.assertRegex(values["pve_host_network_uplink"], NAME_PATTERN)
                self.assertRegex(values["pve_host_network_uplink_mac"], MAC_PATTERN)

    def test_extra_interfaces_declared_once_per_host(self):
        # Ansible does not combine lists across host_vars files: a second file
        # defining the same variable silently replaces the first, so the
        # dropped entries render no interface and nothing warns.
        host_vars_root = ROOT / "inventory/host_vars"
        definitions = {}
        for path in sorted(host_vars_root.rglob("*.yml")):
            host = path.stem if path.parent == host_vars_root else path.parent.name
            if "pve_host_network_extra_interfaces" in (read_yaml(path) or {}):
                definitions.setdefault(host, []).append(path.relative_to(ROOT))

        self.assertEqual(len(definitions), 3)
        for host, paths in definitions.items():
            with self.subTest(host=host):
                self.assertEqual(len(paths), 1, f"multiple definitions: {paths}")

        fixture_root = ROOT / "tests/pve_host_network_extra/fixtures/host_vars"
        fixtures = {
            path.stem: path
            for path in sorted(fixture_root.glob("*.yml"))
            if "pve_host_network_extra_interfaces" in (read_yaml(path) or {})
        }
        self.assertEqual(sorted(fixtures), ["example-node"])
        self.assertEqual(
            read_yaml(fixtures["example-node"])["pve_host_network_extra_interfaces"],
            [
                {"name": "example0", "address": "192.0.2.1/30"},
                {
                    "name": "{{ pve_host_network_corosync_link1_interface }}",
                    "address": "{{ pve_host_network_corosync_link1_address }}",
                    "comment": "corosync link1 (dedicated switch)",
                },
            ],
        )

    def test_extra_interfaces_reference_private_inventory_values(self):
        host_vars_root = ROOT / "inventory/host_vars"
        private_lists = []
        link1_interfaces = []
        for path in sorted(host_vars_root.rglob("*.yml")):
            values = read_yaml(path) or {}
            interfaces = values.get("pve_host_network_extra_interfaces")
            if isinstance(interfaces, str):
                private_lists.append(interfaces)
            elif isinstance(interfaces, list):
                link1_interfaces.extend(
                    interface
                    for interface in interfaces
                    if interface.get("comment") == "corosync link1 (dedicated switch)"
                )

        self.assertEqual(private_lists, ["{{ pve_host_network_private_extra_interfaces }}"])
        self.assertEqual(
            link1_interfaces,
            [
                {
                    "name": "{{ pve_host_network_corosync_link1_interface }}",
                    "address": "{{ pve_host_network_corosync_link1_address }}",
                    "comment": "corosync link1 (dedicated switch)",
                },
                {
                    "name": "{{ pve_host_network_corosync_link1_interface }}",
                    "address": "{{ pve_host_network_corosync_link1_address }}",
                    "comment": "corosync link1 (dedicated switch)",
                },
            ],
        )

    def test_bridge_port_uses_the_inventory_pinned_name(self):
        template = (ROLE / "templates/interfaces.j2").read_text()
        bridge_ports = re.search(r"^\s*bridge-ports\s+(.+)$", template, re.MULTILINE)

        self.assertIsNotNone(bridge_ports)
        self.assertEqual(bridge_ports.group(1), "{{ pve_host_network_uplink }}")
        self.assertNotRegex(bridge_ports.group(1), r"\b(?:eno|enp|ens|enx)[a-zA-Z0-9_.:-]*")

    def test_link_matches_permanent_ethernet_mac_and_same_name(self):
        template = (ROLE / "templates/uplink.link.j2").read_text()

        self.assertIn("MACAddress={{ pve_host_network_uplink_mac }}", template)
        self.assertIn("Type=ether", template)
        self.assertIn("Name={{ pve_host_network_uplink }}", template)

    def test_enforcement_guards_then_writes_both_files_without_reloading(self):
        tasks = read_yaml(ROLE / "tasks/main.yml")
        enforcement = next(
            task for task in tasks
            if task["name"] == "Enforce the pinned host uplink and bridge configuration"
        )
        block = enforcement["block"]
        task_names = [task["name"] for task in block]

        self.assertEqual(
            task_names[0], "Require a pinned uplink identity"
        )
        self.assertIn("Render the MAC-pinned uplink name", task_names)
        self.assertIn("Render the interfaces file", task_names)
        self.assertLess(
            task_names.index("Render the MAC-pinned uplink name"),
            task_names.index("Render the interfaces file"),
        )
        self.assertIn("Report the required controlled reboot", task_names)

        guard = block[0]["ansible.builtin.assert"]["that"]
        self.assertTrue(
            any("pve_host_network_uplink_mac is match" in condition for condition in guard)
        )
        link_task = next(
            task for task in block if task["name"] == "Render the MAC-pinned uplink name"
        )
        bridge_task = next(
            task for task in block if task["name"] == "Render the interfaces file"
        )
        self.assertEqual(link_task["ansible.builtin.template"]["src"], "uplink.link.j2")
        self.assertEqual(
            link_task["ansible.builtin.template"]["dest"],
            "/usr/local/lib/systemd/network/10-pve-host-uplink.link",
        )
        self.assertEqual(bridge_task["ansible.builtin.template"]["src"], "interfaces.j2")
        self.assertEqual(
            bridge_task["ansible.builtin.template"]["dest"], "/etc/network/interfaces"
        )
        self.assertEqual(link_task["notify"], "Rebuild initramfs for pinned interface")
        handlers = read_yaml(ROLE / "handlers/main.yml")
        self.assertEqual(handlers[0]["name"], link_task["notify"])
        self.assertEqual(
            handlers[0]["ansible.builtin.command"]["cmd"], "update-initramfs -u -k all"
        )

        serialized = yaml.safe_dump(block)
        self.assertIn("pve_host_network_uplink_mac", serialized)
        self.assertNotIn("ifreload", serialized)
        self.assertNotRegex(serialized, r"\bansible\.builtin\.reboot\b")

    def test_wake_on_lan_uses_the_same_stable_alias(self):
        host_vars_root = ROOT / "inventory/host_vars"
        enabled = []
        for path in sorted(host_vars_root.rglob("*.yml")):
            values = read_yaml(path) or {}
            if values.get("wol_enable_enabled"):
                enabled.append(values)

        self.assertEqual(len(enabled), 2)
        for values in enabled:
            with self.subTest():
                self.assertEqual(
                    values["wol_enable_interface"],
                    values["pve_host_network_uplink"],
                )
                self.assertEqual(
                    values["wol_enable_mac"], "{{ pve_host_network_uplink_mac }}"
                )

    def test_wake_on_lan_resolves_the_current_name_from_the_pinned_mac(self):
        tasks = read_yaml(ROOT / "roles/wol_enable/tasks/main.yml")
        serialized = yaml.safe_dump(tasks)
        template = (ROOT / "roles/wol_enable/templates/99-wol-enable.rules.j2").read_text()

        self.assertIn("cmd: ip -o link", serialized)
        self.assertIn("wol_enable_interface_resolved", serialized)
        self.assertIn('ATTR{address}=="{{ wol_enable_mac | lower }}"', template)

    def test_enforcement_resolves_network_settings_before_writing(self):
        tasks = read_yaml(ROOT / "roles/pve_host_network/tasks/main.yml")
        enforcement = next(
            task["block"]
            for task in tasks
            if task.get("name") == "Enforce the pinned host uplink and bridge configuration"
        )
        names = [task.get("name") for task in enforcement]
        self.assertLess(
            names.index("Resolve management address and gateway"),
            names.index("Render the interfaces file"),
        )
        serialized = yaml.safe_dump(enforcement)
        template = (ROOT / "roles/pve_host_network/templates/interfaces.j2").read_text()
        self.assertIn("ip", serialized)
        self.assertIn("pve_host_network_primary_iface", serialized)
        self.assertIn("ansible_facts.default_ipv4", serialized)
        self.assertIn("pve_host_network_address_resolved", template)
        self.assertIn("pve_host_network_gateway_resolved", template)


if __name__ == "__main__":
    unittest.main()
