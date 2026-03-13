# AI DevOps Platform

![Release](https://img.shields.io/github/v/release/aac-2502/ai-devops-platform)
![CI](https://github.com/aac-2502/ai-devops-platform/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/github/license/aac-2502/ai-devops-platform)

A reference architecture for deploying AI-powered services using DevOps practices.

Minimal AI + DevOps starter project with:
- a FastAPI inference endpoint (mock LLM responses)
- basic Kubernetes manifests (Deployment, Service, HPA)
- Terraform AWS VPC baseline
- Prometheus manifest for in-cluster scraping
- GitHub Actions CI for syntax/build/infra checks

## Current Scope

This repository is an MVP baseline and does not yet include:
- real external LLM provider integration
- full EKS provisioning
- production-grade CD rollout strategy

## Project Structure

```
api/
	main.py
	llm_client.py
	llm_gateway.py
	vector_store.py
	requirements.txt
docker/
	Dockerfile
k8s/
	deployment.yaml
	service.yaml
	hpa.yaml
observability/
	prometheus.yaml
terraform/
	main.tf
	variables.tf
scripts/
	deploy.sh
.github/workflows/
	ci.yml
	build-image.yml
```

## Tech Stack

- Python 3.10+
- FastAPI + Uvicorn
- Docker
- Kubernetes manifests
- Terraform (AWS provider)
- Prometheus

## Run Locally (API)

From the repository root:

```bash
cd api
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Health check:

```bash
curl http://localhost:8000/
```

Inference example:

```bash
curl -X POST http://localhost:8000/infer \
	-H "Content-Type: application/json" \
	-d '{"prompt":"Explain DevOps in one sentence"}'
```

## Build Container

From the repository root:

```bash
docker build -f docker/Dockerfile -t ai-devops-platform .
```

## Kubernetes Manifests

Apply application manifests:

```bash
kubectl apply -f k8s/
```

Apply Prometheus manifests:

```bash
kubectl apply -f observability/prometheus.yaml
```

## Terraform (AWS VPC Baseline)

From the repository root:

```bash
terraform -chdir=terraform init
terraform -chdir=terraform validate
terraform -chdir=terraform plan
```

## Notes

- `api/llm_client.py` currently returns mock responses.
- `api/vector_store.py` is an experimental local vector utility (ChromaDB), not wired into the FastAPI endpoint.
- `api/llm_gateway.py` is prepared for external LLM integration and currently not called by `api/main.py`.

## Support This Project

- Community donations (USDT): `docs/DONATIONS.md`
- Commercial implementation support: `docs/PRICING.md`
