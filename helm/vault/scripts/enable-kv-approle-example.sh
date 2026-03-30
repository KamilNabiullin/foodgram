#!/usr/bin/env bash
set -euo pipefail

export VAULT_ADDR="${VAULT_ADDR:-http://127.0.0.1:8200}"
export VAULT_TOKEN="${VAULT_TOKEN:-<root-token>}"

vault secrets enable -path=secret kv-v2 || true
vault auth enable approle || true
