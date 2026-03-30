#!/usr/bin/env bash
set -euo pipefail

export VAULT_ADDR="${VAULT_ADDR:-http://127.0.0.1:8200}"
export VAULT_TOKEN="${VAULT_TOKEN:-<root-token>}"

vault policy write redis helm/vault/policies/redis-policy.hcl
vault policy write combined-app helm/vault/policies/combined-app-policy.hcl

vault write auth/approle/role/foodgram-role   token_policies="combined-app,rabbitmq,redis"   token_ttl="1h"   token_max_ttl="4h"

vault read auth/approle/role/foodgram-role/role-id
vault write -f auth/approle/role/foodgram-role/secret-id
