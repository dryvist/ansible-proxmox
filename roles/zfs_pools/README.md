# zfs_pools

Manages ZFS **datasets, quotas, and Proxmox storage registration** for the
per-node pools declared in `tofu-proxmox`'s `node_storage` output.

## Installation

This role ships in the `ansible-proxmox` repository and is applied via
`playbooks/site.yml`. No separate installation is required beyond cloning the
repo and installing collection dependencies:

```bash
git clone https://github.com/jpe-ansible/ansible-homelab-proxmox.git
cd ansible-proxmox
ansible-galaxy install -r requirements.yml
```

## Scope (and what it deliberately does NOT do)

`tofu-proxmox` declares storage; `ansible-proxmox` realizes it. The
Proxmox API cannot create ZFS pools (`zpool create` is an OS operation), so the
contract is split:

| Layer                                      | Owns                                             |
| ------------------------------------------ | ------------------------------------------------ |
| Host commissioning (auto-install / manual) | `zpool create` from physical devices             |
| **this role**                              | datasets, quotas, `pvesm` storage registration   |
| tofu-proxmox                               | references the datastore by `id` on VM/LXC disks |

**Pool creation is opt-in and off by default.** Creating a pool needs the
host-specific device list (`by-id` paths), which is not in the committed
contract, and getting it wrong destroys data. By default the role asserts a
`register=true` pool already exists and manages datasets within it. To allow
creation, set in untracked `host_vars`:

```yaml
zfs_pools_allow_create: true
zfs_pools_devices:
  tank: ["/dev/disk/by-id/...", "/dev/disk/by-id/...", "/dev/disk/by-id/..."]
```

## Inputs

`playbooks/load_tofu.yml` injects `zfs_pools_from_tofu` onto each
proxmox host: the `node_storage[<node>]` entry for that host, keyed by the
host's `proxmox_node_name` (defaults to the inventory hostname). Set
`proxmox_node_name` in `host_vars` when the inventory name differs from the
tofu node name (e.g. inventory `node-a` → tofu `node-b`).

Shape (`zfs_pools_map`):

```yaml
zfs_pools_map:
  tank:
    type: zfspool
    raid: raidz1 # informational
    protected: true # storage-safety (hold/readonly enforcement: design pending)
    register: true # run `pvesm add zfspool` if not already registered
    content: [images, rootdir]
    datasets:
      backups:
        quota: "1T"
        properties: # optional; any zfs property=value
          recordsize: "1M"
          compression: "zstd"
          "com.sun:auto-snapshot": "false"
```

Every declared dataset must set `quota` to a size or the explicit string
`none` for an uncapped dataset; the role fails before any host change if the
key is missing, null, or empty. `none` reconciles to an unset quota
(`zfs set quota=none`).

### App datasets from private inventory

`playbooks/load_tofu.yml` also reads app inventory objects under the `apps/`
prefix in the same S3 bucket as the published OpenTofu inventory. Each object
may publish `storage_datasets` as a list or map. The loader validates the node,
pool, dataset, mountpoint, quota, ZFS properties, snapshot template, and
replication flag, then merges each declaration into that node's existing
`node_storage.pools.<pool>.datasets` map. The pool must already be declared in
`node_storage`.

App datasets are create-only. Missing datasets are created through the same
dataset tasks as `node_storage`, with the declared quota, mountpoint, and
properties applied at creation. Existing app datasets are left unchanged,
including their quota and properties; this path never destroys, renames, or
shrinks one. Their `snapshot_template` is added to the Sanoid policy map and
must name a configured `sanoid_templates` entry.

Replication is a recursive Syncoid pull declared in the receiving node's
`syncoid_jobs`. A dataset marked `replicated: true`, or under an ancestor app
dataset marked so, must sit at or under the source of one of those pulls, or the
loader fails; the app inventory never chooses a replication target or adds
Syncoid jobs. If S3 prefix listing is not granted, provide comma-separated full
object keys through `APPS_STORAGE_INVENTORY_KEYS`; the normal object-storage
read credential is still required to fetch them.

### Root dataset headroom

The role derives `zfs_pools_root_dataset` from `findmnt`, unless a dataset is
set in `host_vars`. It sets `refreservation` to `6G` by default, reads the
current value first, and changes it only when the byte count differs. Set the
dataset or reservation in `host_vars` for a host-specific value. A non-ZFS root
is logged and skipped; a ZFS root whose dataset remains unresolved fails with a
request for a `host_vars` override.

### Node-local bulk datasets

When the declared `bulk` pool exists, the role manages a
`bulk/<inventory-host>` parent with `canmount=off` and `mountpoint=none`, plus
quota-limited apt-cache and atop datasets. Existing datasets are reconciled in
place. A missing dataset is created only when its target path is absent or an
empty directory; nonempty or non-directory paths are left untouched with a
reported skip reason.

### Per-dataset properties

`datasets.<name>.properties` is an optional map of arbitrary ZFS properties
(`recordsize`, `compression`, `readonly`, `atime`, `com.sun:auto-snapshot`,
user properties, …). Each is read with `zfs get -H -o value` and only set when
it differs, so re-runs report no change. Declare values in **ZFS canonical
form** (`recordsize: "1M"`, `compression: "zstd"`, `readonly: "on"`) and
**quote** them so YAML does not coerce `on`/`off`/`true`/`false` to booleans.
`quota` keeps its own dedicated (byte-compared) handling — do not also put it
under `properties`.

### Per-dataset NFS export

`datasets.<name>.nfs_export` (optional) is the exact comma-separated OpenZFS
`sharenfs` option string, set verbatim and compared with
`zfs get -H -o value sharenfs`. Use `ro` or `rw` host-list options to scope
client access; read-only is the safer default for query access:

```yaml
datasets:
  databases:
    nfs_export: "ro,root_squash"
```

Children **inherit** a parent's `sharenfs`, so exporting a namespace parent
(e.g. `bulk/databases`) makes every dataset beneath it queryable read-only
without per-child config; a child can opt out with `sharenfs: "off"` under
`properties`. When any dataset declares `nfs_export`, the role ensures
`nfs-kernel-server` is installed and running. Leave it `null` (the default) for
no export.

For a deliberately root-squashed writable export, `datasets.<name>.nfs_export_permissions`
can set the dataset root's `owner`, `group`, and four-digit octal `mode`. The
role applies these permissions only after setting the declared export options;
the export must still scope write access to its intended clients and retain
root squashing. This does not enable `no_root_squash`.

### Per-dataset Proxmox storage registration (`pvesm_id`)

`datasets.<name>.pvesm_id` (optional) registers **the dataset itself** as its
own distinct Proxmox `zfspool` storage ID, so a VM/LXC disk can target the
dataset directly via `datastore_id`:

```yaml
datasets:
  nvme-splunk:
    quota: "500G"
    pvesm_id: nvme-splunk # register this dataset as its own zfspool storage
```

**Why a quota is not enough.** A `zfspool`-backed VM disk lands at the pool
**root** by default (a sibling of any child dataset), so a plain `quota` on a
child dataset does _not_ confine a disk to it. Registering the dataset itself
(`pvesm add zfspool <pvesm_id> -pool <pool>/<dataset>`) is what makes it a real,
isolated storage target — the disk lives inside the dataset and is capped by its
quota. This is the mechanism behind the `nvme-splunk` and `bulk-splunk` tiers,
which give Splunk a volume-level cap so indexed data can no longer fill a pool.

Registration is gated with `pvesm status --storage <pvesm_id>` and only added
when absent, so re-runs report no change. It is registered with `-content
{{ content | default(['images', 'rootdir']) }}` (both VM and LXC disks by
default; override per-dataset with `content`) on the current node
(`proxmox_node_name`, defaulting to the inventory hostname). Leave `pvesm_id`
unset (the default) to skip registration.

Unlike pool creation, this capability is **not** gated by
`zfs_pools_allow_create` — it is non-destructive against an already-existing
pool. Creating a _new_ pool for a new tier (e.g. `bulk-splunk` on a fresh pool)
still requires the existing `zfs_pools_allow_create: true` + `zfs_pools_devices`
opt-in in untracked `host_vars`; only the dataset registration itself runs
unconditionally on a present pool.

## Database storage namespace (engine- and tier-agnostic)

A reserved `<pool>/databases/<instance>` namespace standardizes where database
data lives, independent of engine (SQLite, PostgreSQL, MySQL, …) or role
(hot/primary, warm/standby, backup/archive). The parent `databases` dataset on
a pool is a lightweight container; each database is its **own child dataset** so
it carries engine-appropriate tuning, its own quota, snapshot policy, and
(optionally) replication.

**Tier → pool.** Pick the pool by latency need, not engine:

| Role                              | Pool              | Why                    |
| --------------------------------- | ----------------- | ---------------------- |
| hot / primary                     | `nvme` (NVMe)     | low-latency random I/O |
| warm / standby / backup / archive | `bulk` (HDD)      | capacity over latency  |

**Engine → `recordsize`.** Match ZFS `recordsize` to the engine's page/IO unit:

| Engine                   | `recordsize` | Notes                                                          |
| ------------------------ | ------------ | -------------------------------------------------------------- |
| PostgreSQL               | `8K`–`16K`   | 8K page; consider a separate WAL dataset, `logbias=throughput` |
| MySQL / MariaDB (InnoDB) | `16K`        | 16K page                                                       |
| SQLite                   | `32K`–`64K`  | balances query reads vs. append writes                         |

Always pair with `compression: "zstd"` and `atime: "off"`. The namespace parent
defaults to a neutral `recordsize: "16K"`; per-instance children override.

**Role → snapshots / replication / export.**

- **primary/hot** → `critical` sanoid template (hourly + long retention); export
  off.
- **warm/standby/backup** → `database` sanoid template (daily, long retention),
  `syncoid` DR replication, and `nfs_export` read-only so the standby is
  queryable from another machine.

The parent is snapshotted/replicated **recursively**, so adding a child instance
inherits snapshots, the DR copy, and (on `bulk`) the read-only export with no
extra wiring. Engine-specific _sync_ mechanisms (e.g. the `sqlite_standby` role,
`pg_basebackup`, `mysqldump`) are separate consumers of this namespace.

## Boot-time import policy

Datasets, quotas and `pvesm` registration are all worthless if the pool is not
imported at boot — every guest stored on it fails to start. Import is driven by
the ZFS cache file plus the systemd units that read it, so the role declares
both for the pools it finds present:

- `cachefile` is set on each present pool (`zpool set cachefile=<path>`). A pool
  at the property default reports `-`, so an untouched pool is set exactly once
  and a converge afterwards reports no change.
- `zfs-import-cache.service` and `zfs-import.target` are **enabled, never
  started**. They run at boot; importing a pool mid-converge on a live
  hypervisor is not a decision this role makes.

| Variable                  | Default                                         | Purpose                                     |
| ------------------------- | ----------------------------------------------- | ------------------------------------------- |
| `zfs_pools_manage_import` | `true`                                          | Manage boot-time import at all.             |
| `zfs_pools_cachefile`     | `/etc/zfs/zpool.cache`                          | Cache file recording which pools to import. |
| `zfs_pools_import_units`  | `[zfs-import-cache.service, zfs-import.target]` | Units enabled to perform the boot import.   |

The pool list comes from `zfs_pools_present`, the same set derived from the
`node_storage` contract, so there is no second list of pools to keep in sync.

## Usage

```bash
# Dry run — storage tasks only
./scripts/run-ansible.sh playbooks/site.yml --tags zfs_pools --check
# Apply
./scripts/run-ansible.sh playbooks/site.yml --tags zfs_pools
```

## Idempotency

- Pools: checked with `zpool list`; only created when explicitly allowed.
- Datasets: checked with `zfs list`; created with `zfs create -p` when absent.
- Quotas: compared in **bytes** (`zfs get -Hp` vs `human_to_bytes(desired)`), so
  `1T` and `1024G` do not cause spurious changes.
- Properties: each `properties` entry compared as a string (`zfs get -H -o
value`) and only `zfs set` when it differs.
- Registration: `pvesm status --storage <pool>` gates `pvesm add`; the same
  check gates per-dataset `pvesm_id` registration.

All ZFS / `pvesm` tasks are skipped under Docker (`ansible_virtualization_type
== 'docker'`) for molecule testing.
