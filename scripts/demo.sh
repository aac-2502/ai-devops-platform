#!/bin/bash
set -e

echo "Cleaning previous containers..."

docker rm -f ai-demo >/dev/null 2>&1 || true

echo "Building platform..."

docker build -f infra/docker/Dockerfile -t ai-devops-platform .

echo "Starting container..."

docker run -d -p 8000:8000 --name ai-demo ai-devops-platform

echo "Waiting for API..."

for i in {1..20}; do
	if curl -sf http://localhost:8000/ >/dev/null; then
		break
	fi
	sleep 1
done

echo "Health check:"
curl -f http://localhost:8000/

echo ""
echo "Inference test:"
curl -X POST http://localhost:8000/infer \
-H "Content-Type: application/json" \
-d '{"prompt":"hello AI"}'

echo ""
echo "Demo completed successfully."