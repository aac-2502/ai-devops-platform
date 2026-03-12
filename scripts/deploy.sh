#!/bin/bash

echo "Building container"

docker build -t ai-devops-platform .

echo "Deploying to Kubernetes"

kubectl apply -f k8s/