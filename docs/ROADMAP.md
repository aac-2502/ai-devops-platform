# Product Roadmap

This roadmap defines the path from technical MVP to public, sellable product.

## Versioning Strategy

- Use Semantic Versioning: MAJOR.MINOR.PATCH
- PATCH: bug fixes and hardening changes
- MINOR: new backward-compatible features
- MAJOR: breaking API or architecture changes

## Milestones

### v0.1.0 - Foundation Demo

Goals:
- Stable API endpoints (`/`, `/infer`)
- Valid local runbook and container build
- Baseline Kubernetes and Terraform validation
- Public repository hygiene and contribution docs

Exit criteria:
- CI green on pull requests
- Demo can be started in under 10 minutes

### v0.2.0 - Production Readiness Lite

Goals:
- Structured logs and consistent error model
- Real `/metrics` endpoint for Prometheus
- Basic auth and rate limiting
- Staging deployment workflow with smoke checks

Exit criteria:
- Observability dashboards with actionable alerts
- Reduced incident detection time

### v0.3.0 - Real LLM Integration

Goals:
- Activate external LLM provider via `api/llm_gateway.py`
- Add retries, timeout policy, and fallback mode
- Track token usage and estimated request cost

Exit criteria:
- Reliable model responses with acceptable error rate
- Cost per request visible in monitoring

### v0.4.0 - RAG MVP

Goals:
- Integrate `api/vector_store.py` into inference flow
- Add ingestion pipeline and source attribution
- Introduce quality evaluation dataset and baseline score

Exit criteria:
- Quality score exceeds non-RAG baseline
- Demo includes sources and confidence metadata

### v0.5.0 - Multi-tenant Beta

Goals:
- Tenant isolation and per-tenant quotas
- Audit trail by tenant and role-based access
- Usage reporting for billing and customer reviews

Exit criteria:
- Multi-tenant tests pass with no data leakage
- Usage reports are consistent and exportable

### v1.0.0 - Public Launch

Goals:
- Security hardening (SAST, secrets scanning, image scanning)
- Signed releases and SBOM for containers
- SLA/SLO documentation and support policy

Exit criteria:
- Public launch checklist complete
- First customer onboarding flow documented

## Working Rules

- Every sprint ships a functional version
- Every version has release notes in `CHANGELOG.md`
- Every major feature has measurable success criteria
