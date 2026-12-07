#!/usr/bin/env bash
set -euo pipefail

export RUN_ANSIBLE_IDENTITIES="${RUN_ANSIBLE_IDENTITIES:-semaphore?,ansible}"
export RUN_ANSIBLE_FALLBACK_ON_ERROR="${RUN_ANSIBLE_FALLBACK_ON_ERROR:-1}"
export RUN_ANSIBLE_SSH_AGENT="${RUN_ANSIBLE_SSH_AGENT:-1}"
export RUN_ANSIBLE_LIMIT_LOCALHOST="${RUN_ANSIBLE_LIMIT_LOCALHOST:-1}"

# The floating major tag follows every green homelab-contracts main commit.
HOMELAB_CONTRACTS_REF=v5
exec nix run "github:jpe-ansible/homelab-contracts/${HOMELAB_CONTRACTS_REF}#run-ansible" -- "$@"
