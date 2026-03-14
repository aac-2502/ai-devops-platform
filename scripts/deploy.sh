#!/bin/bash
set -euo pipefail

echo "Building container"

docker build -f infra/docker/Dockerfile -t ai-devops-platform .

echo "Deploying to Kubernetes"

kubectl apply -f infra/k8s/