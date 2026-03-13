# AI DevOps Platform

![Release](https://img.shields.io/github/v/release/aac-2502/ai-devops-platform)
![CI](https://github.com/aac-2502/ai-devops-platform/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/github/license/aac-2502/ai-devops-platform)

A minimal **AI infrastructure reference architecture** built with modern DevOps practices.

This project demonstrates how to build a lightweight **AI inference service platform** with:

- FastAPI inference API
- Docker containerization
- Kubernetes deployment manifests
- Terraform infrastructure baseline
- Prometheus observability
- GitHub Actions CI

---

# Architecture Overview

Client
│
▼
FastAPI Inference API
│
▼
LLM Gateway
│
├── Mock LLM (current)
└── External LLM providers (future)
│
▼
Prometheus Metrics


Infrastructure layers included:

- Containerized API service
- Kubernetes manifests
- Terraform baseline infrastructure
- Prometheus metrics
- GitHub Actions CI pipelines

---

# Current Scope (MVP)

This repository provides a **baseline AI platform prototype**.

Included:

- FastAPI inference endpoint
- LLM gateway abstraction
- Prometheus metrics
- Docker container build
- Kubernetes deployment manifests
- Terraform AWS VPC baseline
- GitHub Actions CI pipelines

Not yet included:

- external LLM provider integration
- full EKS cluster provisioning
- production rollout strategies
- autoscaling inference infrastructure

---

# Project Structure


api/
├── main.py
├── llm_client.py
├── llm_gateway.py
├── vector_store.py
└── requirements.txt

docker/
└── Dockerfile

k8s/
├── deployment.yaml
├── service.yaml
└── hpa.yaml

observability/
└── prometheus.yaml

terraform/
├── main.tf
└── variables.tf

scripts/
└── deploy.sh

tests/
└── test_api.py

.github/workflows/
├── ci.yml
└── build-image.yml


---

# Tech Stack

- Python 3.10+
- FastAPI + Uvicorn
- Docker
- Kubernetes
- Terraform (AWS)
- Prometheus
- GitHub Actions

---

# Quick Start (Recommended)

Run the platform locally using Docker.

### Build container


make build


### Start platform


make up


### View logs


make logs


### Stop platform


make down


---

# API Endpoints

## Health Check


GET /


Example:


curl http://localhost:8000/


Response:


{
"status": "AI DevOps Platform running"
}


---

## Inference Endpoint


POST /infer


Example request:


curl -X POST http://localhost:8000/infer

-H "Content-Type: application/json"
-d '{"prompt":"Explain DevOps"}'


Example response:


{
"prompt": "Explain DevOps",
"response": "Mock response: Explain DevOps"
}


---

## Metrics Endpoint


GET /metrics


Example:


http://localhost:8000/metrics


Exposes Prometheus metrics such as:

- inference request count
- inference latency
- API usage statistics

---

# Running the API without Docker


cd api

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload


---

# Kubernetes Deployment

Apply application manifests:


kubectl apply -f k8s/


Apply Prometheus configuration:


kubectl apply -f observability/prometheus.yaml


---

# Terraform (AWS Baseline)

Initialize:


terraform -chdir=terraform init


Validate configuration:


terraform -chdir=terraform validate


Plan infrastructure:


terraform -chdir=terraform plan


---

# Notes

- `api/llm_client.py` currently returns mock responses.
- `api/vector_store.py` contains experimental vector storage utilities.
- `api/llm_gateway.py` is prepared for external LLM provider integration.

---

# Future Work

Possible extensions:

- integration with real LLM providers (OpenAI, Ollama, vLLM)
- Kubernetes autoscaling inference pods
- distributed vector database
- advanced CI/CD deployment strategies
- Grafana dashboards for inference observability

---

# Support This Project

Community donations:


USDT → see docs/DONATIONS.md


Commercial support and implementation:


docs/PRICING.md


---

# License

This project is licensed under the MIT License.