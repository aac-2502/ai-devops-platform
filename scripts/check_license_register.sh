#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

FILE="docs/MODEL_DATASET_LICENSES.md"

if [[ ! -s "$FILE" ]]; then
  echo "ERROR: $FILE missing or empty"
  exit 1
fi

echo "[check] License register completeness"

if grep -nEi 'Pending review|Verify license terms|TBD|TODO|<fill>|<to be defined>' "$FILE" >/tmp/license_register_hits.txt; then
  echo "ERROR: Unresolved license/commercial-use entries found in $FILE"
  cat /tmp/license_register_hits.txt
  exit 1
fi

echo "License register check passed"