#!/usr/bin/env bash
set -euo pipefail

VAULT_POD="${VAULT_POD:-vault-0}"
NAMESPACE="${NAMESPACE:-vault}"

kubectl exec -it -n "${NAMESPACE}" "${VAULT_POD}" -- vault operator init
kubectl exec -it -n "${NAMESPACE}" "${VAULT_POD}" -- vault operator unseal <unseal-key-1>
kubectl exec -it -n "${NAMESPACE}" "${VAULT_POD}" -- vault operator unseal <unseal-key-2>
kubectl exec -it -n "${NAMESPACE}" "${VAULT_POD}" -- vault operator unseal <unseal-key-3>
