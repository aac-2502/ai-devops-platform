# Commercial Demo Script (15 Minutes)

Use this script for discovery or first solution call.

## Objective

Show business value quickly, prove technical credibility, and close next-step commitment.

## Audience

- technical buyer
- product owner
- engineering manager
- innovation lead

## Pre-call Checklist (2 minutes before meeting)

- API running locally or in demo environment
- terminal commands prepared
- architecture diagram open (`architecture/architecture.md`)
- pricing and pilot template ready (`docs/PRICING.md`, `docs/PILOT_SOW_TEMPLATE.md`)

## KPI Sheet (Baseline -> Target)

Capture this before the call and validate it with the buyer during Minute 0-3.

| KPI | Baseline (today) | Target (pilot end) | Measurement Method | Owner |
| --- | --- | --- | --- | --- |
| Response time to internal requests | `<e.g. 24h>` | `<e.g. 4h>` | ticket/report timestamp delta | `<name>` |
| Manual effort per request | `<e.g. 20 min>` | `<e.g. 8 min>` | sampled time tracking | `<name>` |
| First-response quality score | `<e.g. 2.8/5>` | `<e.g. 4.0/5>` | reviewer rubric | `<name>` |
| Request handling cost | `<e.g. EUR 12/request>` | `<e.g. EUR 6/request>` | cost model + volume | `<name>` |

Pilot success rule:

- At least 2 KPIs meet target, and no KPI regresses by more than 10%.

Optional demo-friendly KPI examples:

- MTTR for internal support answers
- time to draft release notes/checklists
- percentage of requests resolved without escalation

## 15-Minute Timeline

### Minute 0-3: Problem framing

Talk track:
- "Most teams experimenting with AI cannot bring prototypes to production reliably."
- "This platform reduces the risk between prototype and production-ready delivery."

Discovery question:
- "If this works, which business KPI would you want to improve first?"

### Minute 3-7: Architecture and trust

Talk track:
- "Architecture baseline includes FastAPI service, Kubernetes manifests, Terraform infrastructure, and vector-ready components."
- "Security and governance controls are already embedded for public repository operations."

Proof points:
- `bash scripts/validate_public_repo.sh`
- explain security checks and governance files

### Minute 7-11: Live demo

Commands:

```bash
curl http://localhost:8000/
```

```bash
curl -X POST http://localhost:8000/infer \
	-H "Content-Type: application/json" \
	-d '{"prompt":"Explain DevOps in one sentence"}'
```

Talk track:
- "This is the working baseline. Next step is plugging your real use case into this flow."

### Minute 11-15: Offer and close

Talk track:
- "Recommended path: 1-week AI Infrastructure Assessment, then AI Platform Launch Sprint, then 4-week Pilot if KPI potential is confirmed."
- "This keeps your first commitment small, while preserving a clear path to production value."

Reference:
- show `docs/PRICING.md` and `docs/PILOT_SOW_TEMPLATE.md`

Close question:
- "If I send you the Assessment scope today, can we confirm kickoff this week?"

Commitment options:
- option A: technical workshop (90 min)
- option B: pilot SOW review with procurement
- option C: security deep-dive with architecture team

## Objection Handling Cheat Sheet

Security objection:
- "The repo already runs secret scanning, dependency checks, and public-repo guardrails in CI."

Speed objection:
- "There is already a functional baseline; we are not starting from scratch."

Cost objection:
- "The pilot has weekly milestones and clear KPIs to decide next steps without over-investing."

## Post-call Follow-up (same day)

Send:
1. pilot SOW draft prefilled
2. pricing excerpt for recommended package
3. proposed kickoff date and stakeholder list
