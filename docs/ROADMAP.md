# Product Roadmap

This roadmap defines the path from technical MVP to public, sellable product, with a fast monetization track.

## Current Assessment (2026-03-12)

Status vs `v0.1.0` target:
- Completed: public repo guardrails, CI baseline, API tests, Terraform validation, container/compose alignment
- In progress: Kubernetes manifest validation in CI, release packaging for demo sales
- Not started: commercial artifacts (offer sheet, pricing page, pilot SOW template)

Conclusion:
- The repository is close to `v0.1.0`, but not yet fully "sell-ready".
- Remaining blockers are mostly packaging and go-to-market readiness, not core code stability.

## Versioning Strategy

- Use Semantic Versioning: MAJOR.MINOR.PATCH
- PATCH: bug fixes and hardening changes
- MINOR: new backward-compatible features
- MAJOR: breaking API or architecture changes

## Milestones

### v0.1.0 - Foundation Demo (internal release candidate)

Goals:
- Stable API endpoints (`/`, `/infer`)
- Reproducible local bootstrap (`scripts/bootstrap.sh`)
- Baseline CI and public-repo controls
- Terraform and compose validations green

Exit criteria:
- CI green on pull requests
- Demo can be started in under 10 minutes

### v0.1.1 - Sellable Demo Pack (fast monetization)

Goals:
- One polished demo scenario with script and expected outputs
- Public pricing starter (`Starter`, `Pilot`, `Enterprise`) in docs
- Pilot delivery template and success criteria
- Release notes and version tag ready for external sharing

Exit criteria:
- You can run a commercial demo end-to-end with no manual recovery steps
- You can send a concrete pilot proposal within 24 hours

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

## Fast Monetization Path

1. Package now (`v0.1.1`):
	- ship a demo script, pricing options, pilot SOW template
2. Close first paid pilot (`v0.2.0`):
	- add auth, metrics, and staging rollout confidence
3. Expand value (`v0.3.0` and `v0.4.0`):
	- activate real LLM and RAG for measurable business outcomes
4. Scale accounts (`v0.5.0+`):
	- multi-tenant controls and usage-based monetization

## Working Rules

- Every sprint ships a functional version
- Every version has release notes in `CHANGELOG.md`
- Every major feature has measurable success criteria
