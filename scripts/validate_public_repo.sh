#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

echo "[check] Required governance files"
required_files=(
  "LICENSE"
  "SECURITY.md"
  "CONTRIBUTING.md"
  "CODE_OF_CONDUCT.md"
  "SUPPORT.md"
  "CHANGELOG.md"
  ".github/CODEOWNERS"
  ".github/dependabot.yml"
  "docs/MODEL_DATASET_LICENSES.md"
)

for file in "${required_files[@]}"; do
  if [[ ! -s "$file" ]]; then
    echo "ERROR: Missing or empty required file: $file"
    exit 1
  fi
done

echo "[check] No tracked .env files"
if git ls-files | grep -Eq '(^|/)\.env(\.|$)'; then
  echo "ERROR: Tracked .env file detected"
  git ls-files | grep -E '(^|/)\.env(\.|$)'
  exit 1
fi

echo "[check] Secrets patterns"
if git grep -nE '(AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{36}|AIza[0-9A-Za-z_-]{35}|xox[baprs]-[A-Za-z0-9-]{10,})' -- . ':!terraform/.terraform/**' >/tmp/secret_hits.txt; then
  echo "ERROR: Potential secrets detected"
  cat /tmp/secret_hits.txt
  exit 1
fi

echo "[check] Internal endpoint patterns"
if git grep -nE '(https?://[^ ]*\.(corp|internal|local)(/|$)|https?://(10\.|172\.(1[6-9]|2[0-9]|3[0-1])\.|192\.168\.)|\b[a-zA-Z0-9._-]+\.internal\b)' -- . ':!terraform/.terraform/**' >/tmp/internal_hits.txt; then
  echo "ERROR: Potential internal endpoint detected"
  cat /tmp/internal_hits.txt
  exit 1
fi

echo "[check] Python syntax"
python3 -m py_compile api/main.py api/llm_client.py api/llm_gateway.py api/vector_store.py test_api.py

echo "[check] Terraform validation"
terraform -chdir=terraform init -backend=false -input=false -no-color >/dev/null
terraform -chdir=terraform validate -no-color >/dev/null

echo "All public repo checks passed"
