#!/bin/bash

echo "Building platform..."

docker build -f docker/Dockerfile -t ai-devops-platform .

echo "Starting container..."

docker run -d -p 8000:8000 --name ai-demo ai-devops-platform

sleep 3

echo "Health check:"
curl http://localhost:8000

echo ""
echo "Inference test:"
curl -X POST http://localhost:8000/infer \
-H "Content-Type: application/json" \
-d '{"prompt":"hello AI"}'

echo ""
echo "AI platform demo completed."