#!/usr/bin/env bash
set -euo pipefail

export VAULT_ADDR="${VAULT_ADDR:-http://127.0.0.1:8200}"
export VAULT_TOKEN="${VAULT_TOKEN:-<root-token>}"

vault kv put secret/foodgram/rabbitmq \
  username="foodgram" \
  password="foodgrampassword" \
  vhost="/" \
  exchange="foodgram.tasks"
