# Proxmox Ansible

[![Ansible Lint][lint-badge]][lint-url]
[![Molecule Test][molecule-badge]][molecule-url]

**Automate your Proxmox server setup in minutes instead of hours.**

## What This Does

This project uses [Ansible][ansible]—an industry-standard automation
tool—to configure [Proxmox VE][proxmox] servers automatically. Instead
of manually logging into each server and typing commands, you run one
command and all your servers are configured identically.

### The Problem It Solves

Setting up a Proxmox server properly takes time:

- Installing monitoring tools
- Configuring swap space for memory management
- Tuning kernel parameters for performance
- Setting system limits so applications don't crash

Doing this manually on one server takes 30-60 minutes. On multiple
servers? Hours of repetitive work, with the risk of human error making
each server slightly different.

### The Solution

One converge, and every server gets the same professional configuration.
Converges run through Semaphore, the execution plane;
`scripts/run-ansible.sh` is the runner its template wrapper calls, and the
break-glass path from a workstation:

```bash
./scripts/run-ansible.sh playbooks/site.yml
```

**Time saved**: 30-60 minutes per server
**Consistency**: Every server configured identically
**Repeatability**: Add a new server? One command. Rebuild? One command.

## What Gets Configured

| Component              | What It Does                                   |
| ---------------------- | ---------------------------------------------- |
| **Common Packages**    | Installs utilities: htop, iotop, lm-sensors    |
| **Zram Swap**          | Creates compressed RAM swap with zram          |
| **Kernel Tuning**      | Optimizes memory and disk settings             |
| **System Limits**      | Increases file and process limits              |
| **Crash Diagnostics**  | System crash diagnostics configuration         |
| **LXC Features**       | LXC container feature flags (fuse, nesting)    |
| **Proxmox Monitoring** | Sets up historical monitoring (sysstat, atop)  |
| **NAS Storage**        | Declarative ZFS + Samba NAS for Home Assistant |

### Why Each Matters

- **Common Packages**: See what your server is doing at a glance
- **Zram Swap**: Provides compressed swap without storing swap on a ZFS zvol
- **Kernel Tuning**: Better performance for NVMe drives and VMs
- **System Limits**: Prevents "too many open files" errors under load

## Installation

Requires [Ansible][ansible-install] (Mac, Linux, WSL), SSH access to Proxmox
server(s), and Proxmox VE 8.x.

```bash
git clone https://github.com/jpe-ansible/ansible-homelab-proxmox.git
cd ansible-proxmox
ansible-galaxy install -r requirements.yml --force
cp inventory/hosts.yml.example inventory/hosts.yml
# Edit inventory/hosts.yml with your server details
```

### Inventory resolution

This project consumes a host inventory produced by an upstream
infrastructure-provisioning step. The contract is a single JSON document
containing OpenTofu outputs (such as `host_services`, `node_storage`, and
`containers`); `playbooks/load_tofu.yml` resolves it at run time, in priority
order (first that resolves wins):

1. `TOFU_INVENTORY_PATH` — an explicit local file (pin / override, e.g. tests).
2. **RustFS published artifact** — the inventory JSON published by the
   tofu-proxmox Terrakube workspace. The shared resolver fetches it over the
   network; the resolver reads `BAO_ADDR` and `BAO_TOKEN`.
   Override the object with `TOFU_INVENTORY_S3_URI` when required.

For the canonical resolution order, see the
[role README](https://github.com/jpe-ansible/homelab-contracts/tree/main/ansible/roles/inventory_resolve).

The artifact is expected to already exist in RustFS; provisioning and
publishing it is outside this repo's scope.

## Usage

Converges run through Semaphore, the execution plane. Playbooks read
environment variables.
`scripts/run-ansible.sh` remains the runner the wrapper calls and the
break-glass path from a workstation.

The commands below are that break-glass path, plus local development and
testing.

Test the configuration (doesn't change anything):

```bash
./scripts/run-ansible.sh playbooks/site.yml --check --diff
```

Apply the configuration:

```bash
./scripts/run-ansible.sh playbooks/site.yml
```

### Commissioning a new rack server (PVE 9.x)

Use `playbooks/commission_rack_server.yml` after a new rack server (Dell
PowerEdge, HPE ProLiant, Supermicro, etc.) has PVE 9.x installed via its
BMC's vKVM and has joined the cluster (`pvecm add`):

```bash
ansible-playbook -i inventory playbooks/commission_rack_server.yml -l node-a
```

The play deliberately does NOT import `load_tofu.yml` — that loader is
NAS-focused and would block commissioning. Run `playbooks/site.yml` after
commissioning if you need NAS provisioning.

Rack-server group defaults live in `inventory/group_vars/rack_servers.yml`;
per-host settings (real IPs, BMC addresses, expected hardware) live in
`inventory/host_vars/<node>.yml` (untracked). See
`inventory/host_vars/rack-server.yml.example` for the schema.

### Upgrading Proxmox VE nodes

`playbooks/upgrade.yml` brings a node to the current point release on its
channel (`apt full-upgrade`), then reboots for the new kernel and verifies
`pveversion`. It first imports `playbooks/snapshot.yml`, which snapshots the
ZFS root (boot environment) dataset as a restore point — instant and near-zero
space. An OS upgrade does not touch guest disks (separate datasets), so the
root snapshot, not a guest backup, is the right rollback artifact. It then
applies the `pve_repositories` role, which keeps the node on the
no-subscription channel (deb822 `.sources`, enterprise repo disabled) without
touching the Debian base repos. The published inventory supplies the
FQDN-based `cache_proxy_urls.apt_cache` list. When
`pve_repositories_apt_proxies` is non-empty, apt `http://` fetches are routed
through the first one that answers, or straight to upstream when none does.
The selection is apt's own
`Acquire::http::Proxy-Auto-Detect` hook, because apt accepts exactly one
`Acquire::http::Proxy` value and a pair cannot be expressed as config. Run it
with console access available; the node reboots.

`upgrade_nodes` selects targets (blank or unset means `proxmox`). A Saturday
after the 7th (UTC) targets nothing, so the weekly schedule acts on the first
Saturday of the month. Powered-off voters are powered on first; each node is
touched only while the cluster is quorate with every expected vote and one vote
of headroom, and after its reboot the run waits for full votes and healthy HA.

```bash
# Test (power-on, snapshot, and reboot are skipped in check mode):
./scripts/run-ansible.sh playbooks/upgrade.yml --check --diff

# Apply:
./scripts/run-ansible.sh playbooks/upgrade.yml -e upgrade_nodes=<node>
```

`playbooks/snapshot.yml` is also runnable on its own. If a node's root layout
differs from the `rpool/ROOT/pve-1` default, override `pve_snapshot_dataset`.
The upgrade assumes the node already has working apt repos for its channel
(`apt update` fails loudly otherwise). To upgrade now and reboot later, pass
`-e pve_upgrade_reboot=false`. Roll back a bad upgrade from a rescue boot with
`zfs rollback <snapshot>`.

### Snapshotting one guest before a risky change

`playbooks/guest-snapshot.yml` takes — or removes — one named snapshot of a
single guest (VM or LXC container) by VMID through the PVE API
(`community.proxmox.proxmox_snap`), so a Semaphore template can capture a
restore point before a risky version change on that guest. The guest is
addressed by `pve_guest_snapshot_vmid` and `pve_guest_snapshot_name`
(required); `pve_guest_snapshot_state` (default `present`) removes the
snapshot only when set to `absent`, `pve_guest_snapshot_description` (default
empty) labels it, and `pve_guest_snapshot_vmstate` (default `false`)
includes RAM for VM snapshots. API access reads the same `PROXMOX_VE_*`
environment the cluster role uses; the request is asserted before any API
call and, after a `present` run, the snapshot is read back and asserted to
exist.

```bash
./scripts/run-ansible.sh playbooks/guest-snapshot.yml \
  -e pve_guest_snapshot_vmid=123 -e pve_guest_snapshot_name=pre-upgrade

# Remove the snapshot again:
./scripts/run-ansible.sh playbooks/guest-snapshot.yml \
  -e pve_guest_snapshot_vmid=123 -e pve_guest_snapshot_name=pre-upgrade \
  -e pve_guest_snapshot_state=absent
```

## Customization

All settings have sensible defaults. Override them in
`inventory/group_vars/proxmox/`:

```yaml
# Zram size in MiB: one quarter of RAM, capped at 16 GiB
swap_zram_size: "min(ram / 4, 16384)"
swap_zram_compression_algorithm: zstd
swap_zram_priority: 100

# Kernel tuning (lower swappiness = prefer RAM over swap)
kernel_tuning_swappiness: 10

# System limits (increase for high-load applications)
ulimits_nofile: 65536
```

## Development Environment

This project uses [Nix flakes](https://wiki.nixos.org/wiki/Flakes) +
[direnv](https://direnv.net/) for a reproducible dev environment.

Requires [Nix](https://nixos.org/download/) with flakes enabled and
[direnv](https://direnv.net/docs/installation.html) with [nix-direnv](https://github.com/nix-community/nix-direnv).

```sh
cd ~/git/ansible-proxmox/main    # or any worktree
direnv allow                     # one-time per worktree
```

Tools provided: `ansible`, `ansible-lint`, `molecule`, `sops`, `age`,
`python3` (with paramiko, jsondiff, pyyaml, jinja2), `jq`, `yq`, `pre-commit`.

## Testing

This project includes automated tests using [Molecule][molecule] plus a
OpenTofu inventory loading check:

```bash
# Run the default scenario
ANSIBLE_ALLOW_BROKEN_CONDITIONALS=1 molecule test

# Run the NAS-focused scenario
ANSIBLE_ALLOW_BROKEN_CONDITIONALS=1 molecule test -s nas_storage

# Verify OpenTofu inventory loading locally
TOFU_INVENTORY_PATH=$PWD/tests/inventory_load/tofu_inventory.json \
PROXMOX_VE_HOSTNAME=localhost \
  ansible-playbook tests/inventory_load/verify_inventory.yml \
    -i inventory/hosts.yml -c local
```

### Guest memory budgets

The placement verifier reads optional `nodes.*.memory_budget_mb` values from
published inventory. Each value reserves guest RAM in MiB after the host
reserve. The verifier compares the budget with physical RAM and all PVE guest
allocations, including stopped and unmanaged guests. Templates do not reserve
guest RAM.
Nodes without a published budget report resource fit as unverified.

Run `python3 tests/guest_placement/test_memory_budget.py` to exercise the
production tasks against sanitized PVE API fixtures.

## For Developers

### Pre-commit Hooks

```bash
# pre-commit is provided by the Nix dev environment
pre-commit install
```

### Linting

```bash
ansible-lint
yamllint .
```

## Cost-Benefit Summary

| Metric              | Manual Setup       | With Ansible    |
| ------------------- | ------------------ | --------------- |
| Time per server     | 30-60 min          | 2-5 min         |
| Consistency         | Variable           | 100% identical  |
| Documentation       | In your head       | In the code     |
| Disaster recovery   | Start from scratch | Re-run playbook |
| Onboarding new team | Shadow someone     | Read the code   |

## License

Apache License 2.0 - see [LICENSE](LICENSE) for details.

[lint-badge]: https://github.com/jpe-ansible/ansible-homelab-proxmox/actions/workflows/ansible-lint.yml/badge.svg
[lint-url]: https://github.com/jpe-ansible/ansible-homelab-proxmox/actions/workflows/ansible-lint.yml
[molecule-badge]: https://github.com/jpe-ansible/ansible-homelab-proxmox/actions/workflows/molecule.yml/badge.svg
[molecule-url]: https://github.com/jpe-ansible/ansible-homelab-proxmox/actions/workflows/molecule.yml
[ansible]: https://www.ansible.com/
[proxmox]: https://www.proxmox.com/
[ansible-install]: https://docs.ansible.com/ansible/latest/installation_guide/
[molecule]: https://docs.ansible.com/projects/molecule/

---

> Part of a larger ecosystem of ~40 repos — see how it all fits together.

## CI

Pull requests into `develop` run lint, syntax, contracts, and Molecule coverage
for changed roles. Shared inputs, workflow changes, and unclassified
role/scenario paths widen to the full matrix. Pull requests into `main` and
pushes to `main` or `develop` run the full matrix. Required validation is
aggregated by `Merge Gate`. Public pull-request CI stays on GitHub-hosted
runners.

See the canonical Ansible CI policy in the shared workflow repository README.
