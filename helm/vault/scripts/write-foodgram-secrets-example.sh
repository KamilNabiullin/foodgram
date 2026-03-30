#!/usr/bin/env bash
set -euo pipefail

export VAULT_ADDR="${VAULT_ADDR:-http://127.0.0.1:8200}"
export VAULT_TOKEN="${VAULT_TOKEN:-<root-token>}"

vault kv put secret/foodgram/app \
  SECRET_KEY="<django-secret-key>"

vault kv put secret/foodgram/db \
  POSTGRES_DB="foodgram" \
  POSTGRES_USER="foodgram_user" \
  POSTGRES_PASSWORD="foodgram_password"

vault kv put secret/foodgram/rabbitmq \
  RABBITMQ_DEFAULT_USER="rabbitmq_user" \
  RABBITMQ_DEFAULT_PASS="rabbitmq_password"

vault kv put secret/foodgram/redis \
  REDIS_PASSWORD="redis_password"
