#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

echo "[check] Secret history scan"

if command -v gitleaks >/dev/null 2>&1; then
  gitleaks git --no-banner --redact --verbose --log-opts="--all" .
  echo "Secret history scan passed (gitleaks)"
  exit 0
fi

echo "WARN: gitleaks not found; using regex fallback scan (weaker than gitleaks)"

if git log --all -p -G '(AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{36}|AIza[0-9A-Za-z_-]{35}|xox[baprs]-[A-Za-z0-9-]{10,})' -- . ':!terraform/.terraform/**' >/tmp/secret_history_hits.txt; then
  if [[ -s /tmp/secret_history_hits.txt ]]; then
    echo "ERROR: Potential historical secrets detected"
    head -n 200 /tmp/secret_history_hits.txt
    exit 1
  fi
fi

echo "Secret history fallback scan passed"