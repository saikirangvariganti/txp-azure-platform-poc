#!/bin/bash
# Setup AKS credentials and verify cluster connectivity
set -euo pipefail

RESOURCE_GROUP="${1:-rg-spoke-dev}"
CLUSTER_NAME="${2:-aks-txp-dev}"

echo "=== Getting AKS credentials ==="
az aks get-credentials \
  --resource-group "$RESOURCE_GROUP" \
  --name "$CLUSTER_NAME" \
  --overwrite-existing

echo "=== Verifying cluster connectivity ==="
kubectl cluster-info
kubectl get nodes -o wide

echo "=== Checking namespaces ==="
kubectl get namespaces

echo "=== AKS setup complete ==="
