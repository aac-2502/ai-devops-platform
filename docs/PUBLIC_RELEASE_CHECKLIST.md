# Public Release Checklist

Use this checklist before any public release.

## Security and Secrets

- [ ] No `.env` files tracked in git
- [ ] No credentials, keys, or tokens in tracked files
- [ ] No internal-only endpoints (private IPs, internal domains)
- [ ] Secret scan workflow passes

## Governance

- [ ] `SECURITY.md` is present and current
- [ ] `CONTRIBUTING.md` is present and current
- [ ] `CODE_OF_CONDUCT.md` is present and current
- [ ] `.github/CODEOWNERS` is present and reviewed
- [ ] License file is complete and approved

## Dependencies and Supply Chain

- [ ] Dependabot is enabled
- [ ] CI includes dependency and code scanning
- [ ] Container/image scans pass for required severity thresholds

## Data and Compliance

- [ ] Demo data is synthetic or approved for publication
- [ ] Test fixtures contain no sensitive data
- [ ] Model and dataset licenses reviewed and documented in `docs/MODEL_DATASET_LICENSES.md`

## Release Management

- [ ] `CHANGELOG.md` updated
- [ ] `SUPPORT.md` reflects current support policy
- [ ] Release tag and notes prepared
