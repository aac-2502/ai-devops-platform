# AI DevOps Platform

![Release](https://img.shields.io/github/v/release/aac-2502/ai-devops-platform)
![CI](https://github.com/aac-2502/ai-devops-platform/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/github/license/aac-2502/ai-devops-platform)
![Python](https://img.shields.io/badge/python-3.10+-blue)

AI platform delivery accelerator to go from AI prototype to paid pilot in days, with a production-minded baseline.

## Table Of Contents

- [AI DevOps Platform](#ai-devops-platform)
  - [Table Of Contents](#table-of-contents)
  - [What This Project Is](#what-this-project-is)
  - [Platform Capabilities](#platform-capabilities)
  - [Current Scope (MVP)](#current-scope-mvp)
  - [First 5 Minutes](#first-5-minutes)
  - [Architecture Overview](#architecture-overview)
  - [Project Structure](#project-structure)
  - [Tech Stack](#tech-stack)
  - [Observability](#observability)
  - [Prerequisites](#prerequisites)
  - [Configuration](#configuration)
  - [Quick Start (Docker + Make)](#quick-start-docker--make)
  - [Local Development (Without Docker)](#local-development-without-docker)
  - [Testing](#testing)
  - [API Endpoints](#api-endpoints)
    - [`GET /`](#get-)
    - [`POST /infer`](#post-infer)
    - [`POST /chat`](#post-chat)
    - [`POST /rag`](#post-rag)
    - [`POST /documents`](#post-documents)
    - [`GET /metrics`](#get-metrics)
  - [Kubernetes Deployment](#kubernetes-deployment)
  - [Terraform (AWS Baseline)](#terraform-aws-baseline)
  - [CI Overview](#ci-overview)
  - [Troubleshooting](#troubleshooting)
    - [`ModuleNotFoundError: No module named 'api'`](#modulenotfounderror-no-module-named-api)
    - [`ModuleNotFoundError: No module named 'prometheus_client'`](#modulenotfounderror-no-module-named-prometheus_client)
    - [`pytest: command not found`](#pytest-command-not-found)
  - [Security Note](#security-note)
  - [Features](#features)
  - [Roadmap](#roadmap)
  - [Support](#support)
  - [License](#license)

## What This Project Is

This repository is a commercial-ready delivery baseline for teams that need to validate an AI use case fast and de-risk production adoption.

It includes:

- FastAPI inference API
- Docker containerization
- Kubernetes manifests
- Terraform baseline infrastructure (AWS VPC)
- Prometheus metrics endpoint
- GitHub Actions CI checks

Primary use:

- run technical assessments
- deliver launch sprints
- execute KPI-driven pilots

## Platform Capabilities

This repository demonstrates an AI inference platform architecture with:

- API gateway for LLM inference
- pluggable LLM provider abstraction
- chat endpoint for multi-message prompts
- retrieval-augmented generation (RAG) endpoint
- document ingestion endpoint for indexing source material
- containerized deployment model
- Kubernetes scaling primitives
- Prometheus metrics exposure
- Terraform baseline infrastructure
- CI validation for infra and runtime

This architecture can be extended for:

- vLLM inference clusters
- GPU inference nodes
- multi-provider LLM routing
- autoscaling inference workloads
## Current Scope (MVP)

Included now:

- FastAPI endpoints for health, inference, chat, RAG, documents, and metrics
- LLM call abstraction with mock-first behavior
- Docker image build and local compose run
- Kubernetes deployment/service/HPA manifests
- Terraform AWS VPC baseline
- CI checks for Python, Terraform, Docker, and Kubernetes manifests

Not included yet:

- production-grade external LLM provider integration
- full EKS provisioning
- advanced rollout strategies
- distributed inference autoscaling architecture

## Commercial Positioning

Use this project as a services accelerator, not as a finished multi-tenant SaaS product.

- `Assessment (1 week)`: architecture, risk, and delivery roadmap
- `Launch Sprint (2 weeks)`: hardening, CI, and reproducible delivery baseline
- `Pilot (4 weeks)`: one business use case with measurable KPI outcomes

Commercial artifacts are available in:

- `docs/PRICING.md`
- `docs/PILOT_SOW_TEMPLATE.md`
- `docs/DEMO_SCRIPT.md`

## First 5 Minutes

From repository root:

```bash
make build
make up

curl http://localhost:8000/
curl -X POST http://localhost:8000/infer \
  -H "Content-Type: application/json" \
  -d '{"prompt":"Explain DevOps"}'
```

Expected response:

```json
{
	"status": "AI DevOps Platform running"
}
```

## Architecture Overview

```mermaid
graph TD

Client
	|
	v
FastAPI Inference API (api/main.py)
	|
	v
LLM Gateway abstraction
	|-- Mock fallback client
	\-- External provider integration (future)
	|
	v
Prometheus metrics (/metrics)
```

Infrastructure layers:

- Containerized API service
- Kubernetes manifests (`infra/k8s/`)
- Terraform baseline (`infra/terraform/`)
- GitHub Actions automation (`.github/workflows/`)

## Project Structure

```text
.github/
    workflows/
        ci.yml
        build-image.yml

api/
	main.py
	llm_client.py
	llm_gateway.py
	metrics.py
	vector_store.py
	requirements.txt

infra/
	docker/
		Dockerfile
	k8s/
		deployment.yaml
		deployment-llm.yaml
		service.yaml
		service-llm.yaml
		hpa.yaml
	terraform/
		main.tf
		variables.tf
		outputs.tf

observability/
	prometheus.yaml

scripts/
	bootstrap.sh
	demo.sh
	deploy.sh
	load_test_k6.js
	validate_public_repo.sh

tests/
	test_api.py
```

## Tech Stack

- Python 3.10+
- FastAPI + Uvicorn
- Docker + Docker Compose
- Kubernetes manifests
- Terraform (AWS provider)
- Prometheus client metrics
- GitHub Actions CI

## Observability

The API exposes Prometheus metrics via:

GET /metrics

Metrics currently include:

- inference request count
- inference latency
- API request statistics

Prometheus manifests are provided under:

observability/prometheus.yaml

## Prerequisites

For local development and validation:

- Python 3.10 or newer
- `pip` and `venv`
- Docker + Docker Compose v2
- `make`
- Optional: `kubectl`, `terraform` for infra steps

## Configuration

Runtime settings:

- `LLM_URL`: Optional URL for external LLM gateway integration.
- `LLM_STRICT`: If `true`, fail requests when the external LLM backend fails instead of returning fallback mock output.
- `OLLAMA_URL`: RAG backend URL (defaults to local Ollama API endpoint).
- `OLLAMA_MODEL`: Model name used by the RAG pipeline.
- `OLLAMA_TIMEOUT_SECONDS`: Timeout for RAG backend requests.

Notes:

- In `docker-compose.yml`, `LLM_URL` stays empty by default to preserve mock-first inference behavior.
- Keep `LLM_STRICT=false` for local demos that intentionally use fallback behavior.
- Set `LLM_STRICT=true` in staging/production-like environments to surface backend errors early.
- `docker-compose.yml` defines `OLLAMA_*` variables pointing to `host.docker.internal`, so you can use a host Ollama process for local RAG testing.
- In Kubernetes, RAG variables are wired to `llm-service`.

## Quick Start (Docker + Make)

From repository root:

```bash
make build
make up
make logs
```

API should be available at:

```text
http://localhost:8000
```

Stop and clean up:

```bash
make down
```

## Local Development (Without Docker)

From repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r api/requirements.txt
```

Run API from root:

```bash
uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload
```

Alternative (if you `cd api` first):

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

## Testing

Canonical test path in this repository is `tests/`.

Recommended command from repository root:

```bash
./.venv/bin/python -m pytest -q
```

If you are already in an activated venv:

```bash
python -m pytest -q
```

## API Endpoints

### `GET /`

Health check.

```bash
curl http://localhost:8000/
```

Example response:

```json
{
	"status": "AI DevOps Platform running"
}
```

### `POST /infer`

Inference endpoint.

```bash
curl -X POST http://localhost:8000/infer \
	-H "Content-Type: application/json" \
	-d '{"prompt":"Explain DevOps in one sentence"}'
```

Example response:

```json
{
	"prompt": "Explain DevOps in one sentence",
	"response": "Mock response: Explain DevOps in one sentence"
}
```

### `POST /chat`

Chat completion endpoint.

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Hola"}]}'
```

### `POST /rag`

RAG query endpoint.

```bash
curl -X POST http://localhost:8000/rag \
  -H "Content-Type: application/json" \
  -d '{"prompt":"Explain what this platform does"}'
```

### `POST /documents`

Document ingestion endpoint.

```bash
curl -X POST http://localhost:8000/documents \
  -F "file=@./sample.pdf"
```

### `GET /metrics`

Prometheus metrics endpoint.

```bash
curl http://localhost:8000/metrics
```

Includes metrics such as request counts and inference latency.

## Kubernetes Deployment

Apply manifests:

```bash
kubectl apply -f infra/k8s/
```

Apply Prometheus configuration:

```bash
kubectl apply -f observability/prometheus.yaml
```

## Terraform (AWS Baseline)

From repository root:

```bash
terraform -chdir=infra/terraform init
terraform -chdir=infra/terraform validate
terraform -chdir=infra/terraform plan
```

## CI Overview

Main CI workflow (`.github/workflows/ci.yml`) runs:

- Python dependency install and syntax validation
- API tests (`pytest -q`)
- Terraform init/validate + tfsec scan
- Docker Compose config validation + Docker Scout quickview (informational) + Trivy scan
- Kubernetes lint and schema validation

## Troubleshooting

### `ModuleNotFoundError: No module named 'api'`

Symptom: collection fails before tests execute.
Cause: tests executed outside the project environment or wrong working context.
Fix:

```bash
cd /path/to/ai-devops-platform
./.venv/bin/python -m pytest -q
```

### `ModuleNotFoundError: No module named 'prometheus_client'`

Symptom: app import fails from `api/main.py`.
Cause: runtime dependencies missing in the active environment.
Fix:

```bash
./.venv/bin/python -m pip install -r api/requirements.txt
```

### `pytest: command not found`

Symptom: shell cannot resolve `pytest` binary.
Cause: you are not using the project virtual environment.
Fix:

```bash
./.venv/bin/python -m pytest -q
```

### `Docker build fails with [Errno 28] No space left on device`

Symptom: image build fails while installing Python dependencies.
Cause: heavy ML dependencies (especially `torch`) and pip cache growth can exhaust disk on CI runners.
Fix:

```bash
docker build -f infra/docker/Dockerfile -t ai-devops-platform .
```

Notes:

- The Dockerfile uses `pip --no-cache-dir` to reduce layer size.
- `api/requirements_rag.txt` pins Linux Torch to CPU wheel (`torch==2.6.0+cpu`) to avoid pulling CUDA packages.

## Security Note

This repository is an MVP baseline and is not production hardened yet.
Before production use, add at least:

- authentication and authorization
- secrets management (avoid plaintext env defaults)
- rate limiting and abuse protection
- stronger runtime hardening and dependency governance

## Features

- LLM inference API
- Chat endpoint
- Retrieval Augmented Generation (RAG)
- Document ingestion pipeline
- Vector search (FAISS)
- Observability via Prometheus
- Docker / Kubernetes deployment
- Unit tests with pytest
- 
## Roadmap

- integrate external LLM providers for non-mock inference
- add production-ready deployment strategy
- improve observability with dashboards and alerts
- expand automated tests (integration and load)

## Support

Community donations:

- See `docs/DONATIONS.md`

Commercial implementation support:

- See `docs/PRICING.md`

## License

This project is licensed under the MIT License.