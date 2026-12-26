# sanoid

Schedules and prunes ZFS snapshots with [sanoid](https://github.com/jimsalterjrs/sanoid)
— local point-in-time protection (accidental delete / corruption rollback). It
is **layer 1** of the storage-resiliency model; cross-node replication
(syncoid) and guest backups (PBS) are separate roles.

## Installation

This role ships in the `ansible-proxmox` repository and is applied via
`playbooks/site.yml`. No separate installation is required beyond cloning the
repo and installing collection dependencies:

```bash
git clone https://github.com/jpe-ansible/ansible-homelab-proxmox.git
cd ansible-proxmox
ansible-galaxy install -r requirements.yml
```

## Scope

- Installs the `sanoid` package, renders `/etc/sanoid/sanoid.conf`, and enables
  `sanoid.timer`.
- Configures only datasets assigned in `sanoid_datasets` or live `syncoid_jobs`
  targets when replica retention is enabled; templates alone take no snapshots.
- Guest disk datasets named `vm-<vmid>-disk-<index>` or
  `subvol-<vmid>-disk-<index>` under `rpool/data` use `rpool_guest`, unless
  they are assigned `scratch` (no snapshots); other datasets retain their
  configured template.
- Package install + timer are skipped under Docker so molecule can converge.

## Variables

| Variable                             | Default                                        | Description                                        |
| ------------------------------------ | ---------------------------------------------- | -------------------------------------------------- |
| `sanoid_enabled`                     | `true`                                         | Master enable for the role                         |
| `sanoid_timer_enabled`               | `true`                                         | Enable/start `sanoid.timer`                        |
| `sanoid_templates`                   | critical / media / scratch                     | Retention templates by criticality tier            |
| `sanoid_rpool_guest_dataset_pattern` | `^rpool/data/(vm\|subvol)-[0-9]+-disk-[0-9]+$` | Guest dataset names receiving the shorter template |
| `sanoid_rpool_guest_template_name`   | `rpool_guest`                                  | Template assigned to matching guest datasets       |
| `sanoid_datasets`                    | `{}`                                           | Map of `dataset => { use_template, recursive, … }` |
| `sanoid_replica_retention_enabled`   | `false`                                        | Add retention stanzas for live syncoid targets     |
| `sanoid_replica_default_class`       | group default (`fast`)                         | Retention class used when a job has no override    |
| `sanoid_replica_templates`           | group-defined                                  | Defines the `replica_*` templates                  |
| `sanoid_rpool_guest_monthly`         | `0`                                            | Monthly snapshots for recursive guest datasets     |

Quote `yes`/`no` values — sanoid wants literal `yes`/`no`, and unquoted YAML
coerces them to booleans.

The `rpool_guest` template keeps 6 hourly, 7 daily, and 4 weekly snapshots,
with monthly and yearly retention disabled. The existing `critical` template
remains at 36 hourly, 30 daily, 8 weekly, and 6 monthly snapshots, so bulk
datasets assigned to `critical` are unchanged.

With `sanoid_replica_retention_enabled`, the role derives stanzas for
`syncoid_jobs` targets under `bulk/replica/`, `backup/replica/`, or
`bulk/object/`, including descendants of recursive targets. Jobs may
set `sanoid_replica_class`; other jobs use the group default. The `slow` class
keeps 1 hourly, 14 daily and 3 monthly snapshots, while `fast` keeps 1 hourly,
7 daily and 1 monthly snapshot. The `week` class keeps 1 hourly and 7 daily
snapshots. The `lean` class keeps 1 hourly and 2 daily snapshots. Replica templates disable new snapshots and prune `autosnap_*` names
only. Sources need daily and monthly Sanoid snapshots for all retention
classes to have snapshots to retain.

## Usage

```yaml
sanoid_datasets:
  "rpool/data/nas": { use_template: critical, recursive: "yes" }
  "nvme1/siem/splunk-hot": { use_template: critical }
  "nvme1/siem/cribl-pq": { use_template: scratch } # transient, no snapshots
```

Where a dataset name embeds a guest VMID, derive it at runtime from the S3 tofu
inventory injected by `playbooks/load_tofu.yml` — `splunk_vm_from_tofu` and
`containers_from_tofu` (see the per-node files in `inventory/host_vars/`) — rather than
hard-coding it, so a VMID renumber flows through with no edit.

```bash
./scripts/run-ansible.sh playbooks/site.yml --tags sanoid
sanoid --monitor-snapshots   # health check after a few cycles
```
