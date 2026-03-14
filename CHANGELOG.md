# Changelog

All notable changes to this project will be documented in this file.

The format is based on Keep a Changelog and this project uses Semantic Versioning.

## [0.3.1] - 2026-03-14

### Fixed
- Demo path consistency for Docker image build (`infra/docker/Dockerfile`)
- Public repo validation script portability for Python executable resolution (`python3`/`python` fallback)
- Public repo validation compatibility with relocated Terraform directory (`infra/terraform` fallback)
- False positive handling for Docker local development endpoint (`host.docker.internal`)

### Improved
- RAG document loader alignment with current vector-store API (`add_documents`)
- README positioning for commercial use (assessment -> launch sprint -> pilot)
- CI workflow consistency for image build path and branch trigger strategy

## [0.3.0] - 2026-03-14

### Added
- Chat endpoint `/chat`
- Retrieval Augmented Generation endpoint `/rag`
- Document ingestion endpoint `/documents`
- Prometheus metrics endpoint `/metrics`
- Basic RAG pipeline with FAISS
- Unit tests for API and RAG pipeline behavior

### Improved
- Error handling in `/infer`
- Logging for LLM failures
- Lazy RAG dependency loading and safer vector-store initialization
- Kubernetes runtime wiring for RAG environment variables and `/tmp` writable mount
- Docker image hardening and consolidated dependency install for RAG runtime

---

## [0.2.0] - 2026-03-13

### Added

- Prometheus metrics integration
- Docker + Docker Compose runtime
- Makefile developer workflow
- CI validation improvements
- RAG scaffolding modules
- Expanded project documentation
- Production-style repository structure

---

## [0.1.0] - 2026-03-12

### Added

- FastAPI baseline endpoint and inference mock
- Kubernetes baseline manifests
- Terraform VPC baseline and validation
- GitHub Actions CI foundation