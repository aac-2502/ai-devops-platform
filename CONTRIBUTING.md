# Contributing

Thank you for contributing to this project.

## Development Setup

1. Create a virtual environment
2. Install dependencies from `api/requirements.txt`
3. Run tests with `pytest -q`
4. Run Terraform validation:
   - `terraform -chdir=terraform init -backend=false`
   - `terraform -chdir=terraform validate`

## Pull Request Rules

1. Create a branch from `main`
2. Keep pull requests focused and small
3. Add or update tests for behavior changes
4. Update docs when commands, APIs, or workflows change
5. Ensure CI is green before requesting review

## Commit Message Format

Use a concise style:
- `feat(scope): ...`
- `fix(scope): ...`
- `chore(scope): ...`
- `docs(scope): ...`

## Security

Do not commit:
- `.env` files
- credentials, API keys, tokens
- internal-only endpoints or private hostnames

If you find a security issue, report it using `SECURITY.md`.
