# Sprint Backlog

This backlog maps technical tickets, Definition of Done, and success metrics.

## Backlog Tracking Rules

- Status values: `todo`, `in-progress`, `done`, `blocked`
- Priority values: `P0`, `P1`, `P2`
- Every sprint must include both:
	- technical reliability tickets
	- monetization tickets (demo, offer, pilot conversion)

## Global Definition of Done

1. Changes merged via pull request
2. Required CI checks pass
3. Documentation updated when behavior changes
4. No secrets or sensitive data in repository
5. Changelog entry added for user-visible changes

## Sprint 0 - Public Repository Readiness

| ID | Priority | Status | Ticket | Definition of Done | Success Metric |
| --- | --- | --- | --- | --- | --- |
| S0-T01 | P0 | done | Define license | `LICENSE` is complete and approved | License checker passes |
| S0-T02 | P0 | done | Security policy | `SECURITY.md` with disclosure path | Response SLA documented |
| S0-T03 | P1 | done | Contribution guides | `CONTRIBUTING.md` and `CODE_OF_CONDUCT.md` in root | New contributor opens PR with no confusion |
| S0-T04 | P1 | done | Ownership rules | `.github/CODEOWNERS` covers critical paths | Owner review requested automatically |
| S0-T05 | P1 | done | Issue and PR templates | Templates active in `.github` | 90 percent of new issues have required metadata |
| S0-T06 | P0 | done | Repo guardrails | CI validation script runs on PR | 0 blocked merges due to missing policy files |
| S0-T07 | P1 | done | Dependabot | `.github/dependabot.yml` active | Security update PRs open automatically |
| S0-T08 | P0 | done | Secret scanning | gitleaks workflow active | 0 exposed secrets on default branch |

## Sprint 1 - Foundation Demo (v0.1.0)

| ID | Priority | Status | Ticket | Definition of Done | Success Metric |
| --- | --- | --- | --- | --- | --- |
| S1-T01 | P0 | done | API contract tests | Tests for `/` and `/infer` pass | 100 percent endpoint test pass rate |
| S1-T02 | P0 | done | Local bootstrap script | `scripts/bootstrap.sh` sets up env and dependencies | Setup time below 20 minutes |
| S1-T03 | P1 | done | Container runbook | Docker build and run documented and reproducible | First run success from clean machine |
| S1-T04 | P0 | done | IaC baseline validation | Terraform init/validate pass in CI | 100 percent Terraform validation pass |
| S1-T05 | P0 | todo | K8s baseline sanity checks | Manifest lint/validation integrated in CI | 0 invalid manifest merges |

## Sprint 1.1 - Monetization Fast Track (v0.1.1)

| ID | Priority | Status | Ticket | Definition of Done | Success Metric |
| --- | --- | --- | --- | --- | --- |
| S1M-T00 | P0 | todo | Assessment offer launch | Add `AI Infrastructure Assessment` package with scope, pricing, and CTA | First closed paid engagement |
| S1M-T01 | P0 | todo | Demo script productizado | Create `docs/DEMO_SCRIPT.md` with reproducible flow and expected outputs | 100 percent of demos run without manual fixes |
| S1M-T02 | P0 | todo | Pricing starter | Publish `docs/PRICING.md` with assessment-first ladder and clear scope boundaries | First quote turnaround < 24h |
| S1M-T03 | P0 | todo | Pilot offer template | Add `docs/PILOT_SOW_TEMPLATE.md` with timeline, deliverables, acceptance criteria | Pilot proposal sent same day |
| S1M-T04 | P1 | todo | Lead capture docs | Add `docs/QUALIFICATION_CHECKLIST.md` for discovery calls | Improved qualified lead ratio |
| S1M-T05 | P1 | todo | Public release collateral | Add screenshots, architecture diagram, and value proposition in README | Conversion from visitor to contact |

## Sprint 2 - Readiness Lite (v0.2.0)

| ID | Priority | Status | Ticket | Definition of Done | Success Metric |
| --- | --- | --- | --- | --- | --- |
| S2-T01 | P0 | todo | Structured logs | JSON logs with request IDs | 95 percent parseable log lines |
| S2-T02 | P0 | todo | Error model | Standard error payload for all 4xx/5xx | Reduced mean debug time |
| S2-T03 | P0 | todo | Metrics endpoint | `/metrics` exported and scraped | Prometheus target health = up |
| S2-T04 | P0 | todo | Basic auth and limits | API key/JWT and throttling enabled | Unauthorized access rate approaches 0 |
| S2-M01 | P0 | todo | Paid pilot KPI dashboard | Track adoption, latency, and cost KPIs by pilot account | Pilot renewal intent rate |

## Sprint 3 - LLM Integration (v0.3.0)

| ID | Priority | Status | Ticket | Definition of Done | Success Metric |
| --- | --- | --- | --- | --- | --- |
| S3-T01 | P0 | todo | Real provider integration | `llm_gateway` is wired by feature flag | Model response success above 95 percent |
| S3-T02 | P0 | todo | Resilience controls | Timeout/retry/circuit policy implemented | External dependency failure impact reduced |
| S3-T03 | P0 | todo | Cost telemetry | Token and cost metrics captured | Cost per request tracked in dashboard |
| S3-M01 | P1 | todo | Usage-based packaging | Define usage tiers and overage policy | Gross margin per account |

## Sprint 4 - RAG MVP (v0.4.0)

| ID | Priority | Status | Ticket | Definition of Done | Success Metric |
| --- | --- | --- | --- | --- | --- |
| S4-T01 | P0 | todo | Retrieval pipeline | Document ingestion and retrieval in flow | Quality score improves versus baseline |
| S4-T02 | P0 | todo | Source attribution | Responses include source references | 80 percent of responses include citations |
| S4-T03 | P0 | todo | Eval dataset | Baseline dataset and regression checks in CI | No quality regression above threshold |
| S4-M01 | P1 | todo | Vertical demo package | One industry-ready storyline and dataset | Faster sales cycle |

## Sprint 5 - Multi-tenant Beta (v0.5.0)

| ID | Priority | Status | Ticket | Definition of Done | Success Metric |
| --- | --- | --- | --- | --- | --- |
| S5-T01 | P0 | todo | Tenant isolation | Tenant-aware request and data boundaries | 0 cross-tenant data leakage issues |
| S5-T02 | P0 | todo | Quotas and reports | Quota controls and usage reports available | Billing report variance under 5 percent |

## Sprint 6 - Public Launch (v1.0.0)

| ID | Priority | Status | Ticket | Definition of Done | Success Metric |
| --- | --- | --- | --- | --- | --- |
| S6-T01 | P0 | todo | Security hardening | SAST, dependency, and image scans required | No unresolved critical findings |
| S6-T02 | P0 | todo | Release discipline | Signed releases and changelog policy enforced | 100 percent releases with notes and tags |
| S6-T03 | P1 | todo | Support operations | `SUPPORT.md` and incident workflow published | Support response targets achieved |
