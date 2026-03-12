#!/bin/bash
set -euo pipefail

echo "Building container"

docker build -f docker/Dockerfile -t ai-devops-platform .

echo "Deploying to Kubernetes"

kubectl apply -f k8s/