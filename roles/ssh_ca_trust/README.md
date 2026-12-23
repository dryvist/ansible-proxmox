# ssh_ca_trust

Distribute trust in the OpenBao SSH client CA (the `ssh-certificate-authority`
ADR) while preserving static `authorized_keys` access.

## Installation

Ships in this repository's roles; no separate install. Applied via
`playbooks/site.yml`, gated inert (`ssh_ca_trust_rollout_enabled: false`)
unless a group flips rollout on for that host class.

## Usage

```bash
./scripts/run-ansible.sh playbooks/site.yml --tags ssh_ca_trust
```

## What it does

1. Preflights: pinned CA fingerprint + `BAO_ADDR` present, clock
   NTP-synchronized (certificate validity is time-bound).
2. Fetches the CA public key and verifies it against the **pinned
   fingerprint** (`SSH_CA_FINGERPRINT`). Fail-closed — never trust-on-first-use.
3. Writes `/etc/ssh/trusted-user-ca-keys.pem` (multi-key: CA rotation appends
   the new issuer via `ssh_ca_trust_extra_ca_keys` first, drops the old after
   cert-TTL drain), the per-user `AuthorizedPrincipalsFile` map under
   `/etc/ssh/principals/`, and a late-numbered `sshd_config.d` drop-in. The
   drop-in also turns off sign-in by typed password over SSH
   (`PasswordAuthentication no`, `KbdInteractiveAuthentication no`); console
   sign-in is not affected.
4. Proves the **effective** config (`sshd -T`) resolves to the CA directives,
   and that a static root key still authenticates (human lockout guard).
5. On opted-in PVE host groups, pushes the same client trust into every
   **running** LXC via `pct` and eligible Debian VM (SSH-reached) selected from the
   published inventory via the QEMU guest agent (no SSH chicken-and-egg).
   Non-running containers are reported as blockers — static-key retirement
   stays gated on every guest carrying CA trust. Each container's sshd is
   hardened to the same `PasswordAuthentication no` /
   `KbdInteractiveAuthentication no` / principal-scoped `AllowUsers` as a PVE
   node, best-effort installs `openssh-server` on an apt-based guest that
   lacks it, and — where sshd is present — proves the **effective** config
   carries that hardening before recording the container as ready in
   `ssh_ca_trust_lxc_ready` (keyed by CTID; a container without sshd is
   recorded not-ready, never failed over its package manager).
   Containers declaring `ostype: nixos` in `pct config` get the same managed
   files but no sshd drop-in — their `sshd_config` is generated on the Nix
   side, which must itself point at the role's CA/principals/certificate
   paths; until it does they run every in-guest command through the
   `/run/current-system/sw/bin` PATH and are recorded not-ready, never
   failed.
   With host certificate signing enabled, a missing Ed25519 host public key
   skips signing and the trust push for that CTID and emits a warning.
   VMs must be SSH-reached in the published inventory, running locally, and
   confirmed as Debian by a responding guest agent. VMs without guest exec are
   logged and skipped. `ssh_ca_trust_manage_vms` follows the existing
   host-class rollout gate and defaults to enabled. VM principals default to
   `debian: [ansible, semaphore]`, matching the apps role.

## Principals (default-deny)

| Host class    | User | Principals             |
| ------------- | ---- | ---------------------- |
| PVE node      | root | `ansible`, `semaphore` |
| LXC (via pct) | root | `ansible`, `semaphore` |

`ai-agent` is **never** a hypervisor root principal; it reaches guest-level
accounts only where a group opts in via `ssh_ca_trust_principals` /
`ssh_ca_trust_lxc_principals` overrides.

## Variables

See `defaults/main.yml` — notably `ssh_ca_trust_ca_fingerprint` (required,
env `SSH_CA_FINGERPRINT`), `ssh_ca_trust_bao_addr` (env `BAO_ADDR`),
`ssh_ca_trust_extra_ca_keys` (rotation), the principals maps, and
`ssh_ca_trust_lxc_allow_users_extra` (default `[]`) — extra `AllowUsers`
entries for a container that also has a non-root user logging in over SSH
(git-over-ssh, sftp-only, rsync/backup-pull); set per-host/group in
inventory, never in this role.

`ssh_ca_trust_lxc_exec_timeout` sets the time limit in whole seconds for each
container's certificate probe, certificate install, and CA trust push
(default `60`, must be positive). The role warns when a step times out,
records the container as not ready, and continues with the others.

`ssh_ca_trust_kex_enabled` defaults to `true`. On the host, the role queries
`ssh -Q kex` and writes only the supported entries from
`ssh_ca_trust_kex_preferred` into the shared CA drop-in. The default order is
ML-KEM, the two SNTRUP hybrid names, then the two classical curve25519 names.
The client's preference order selects the negotiated algorithm; the server
list is an allow-list, and its ordering documents intent. At least one
classical curve25519 algorithm must remain. The drop-in passes `sshd -t`
before installation, and `sshd -T` must report the complete selected list.
Check mode still queries support and checks the fallback, but cannot verify
the unwritten list against the effective configuration. Disabling KEX
management omits the directive from the shared drop-in.

The drop-in also takes AES-128, AES-192, SHA-1, SHA-256 and UMAC out of
OpenSSH's default ciphers and MACs. AES-256, ChaCha20 and SHA-512 remain, and
a newer OpenSSH keeps its own additions. Root's client configuration names
ChaCha20 first, because Proxmox uses it for migration and replication and names
AES-CTR first itself.
