#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

echo "[bootstrap] Preparing local environment"

if ! command -v python3 >/dev/null 2>&1; then
	echo "ERROR: python3 is required"
	exit 1
fi

if [[ ! -d .venv ]]; then
	python3 -m venv .venv
fi

source .venv/bin/activate
python -m pip install --upgrade pip >/dev/null
pip install -r api/requirements.txt pytest >/dev/null

echo "[bootstrap] Running local quality checks"
pytest -q
terraform -chdir=terraform init -backend=false -input=false -no-color >/dev/null
terraform -chdir=terraform validate -no-color >/dev/null
docker compose config >/dev/null

echo "[bootstrap] Environment ready"
echo "Next steps:"
echo "1) source .venv/bin/activate"
echo "2) uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload"
echo "3) docker compose up --build (optional, if Docker daemon is running)"