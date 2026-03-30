#!/usr/bin/env bash
set -euo pipefail

RELEASE_NAME="${RELEASE_NAME:-foodgram}"
NAMESPACE="${NAMESPACE:-foodgram}"
CHART_DIR="$(cd "$(dirname "$0")" && pwd)"

kubectl get namespace "${NAMESPACE}" >/dev/null 2>&1 || kubectl create namespace "${NAMESPACE}"

helm dependency update "${CHART_DIR}"

helm secrets upgrade --install "${RELEASE_NAME}" "${CHART_DIR}" \
  -n "${NAMESPACE}" \
  --create-namespace \
  -f "${CHART_DIR}/values.yaml" \
  -f "${CHART_DIR}/values.local.yaml" \
  -f "${CHART_DIR}/values.secrets.yaml"
