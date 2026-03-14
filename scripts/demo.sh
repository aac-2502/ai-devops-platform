#!/bin/bash
set -e

echo "Cleaning previous containers..."

docker rm -f ai-demo >/dev/null 2>&1 || true

echo "Building platform..."

docker build -f infra/docker/Dockerfile -t ai-devops-platform .

echo "Starting container..."

docker run -d -p 8000:8000 --name ai-demo ai-devops-platform

echo "Waiting for API..."

sleep 3

echo "Health check:"
curl http://localhost:8000

echo ""
echo "Inference test:"
curl -X POST http://localhost:8000/infer \
-H "Content-Type: application/json" \
-d '{"prompt":"hello AI"}'

echo ""
echo "Demo completed successfully."