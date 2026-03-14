#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Usage: $0 <version>"
  echo "Example: $0 0.4.1"
  exit 1
fi

version="$1"
version="${version#v}"

if [[ ! "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
  echo "ERROR: version must follow SemVer MAJOR.MINOR.PATCH (example: 0.4.1)"
  exit 1
fi

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_root"

printf '%s\n' "$version" > VERSION

sed -i.bak -E "s|(image:[[:space:]]+ai-devops-platform:)v?[0-9]+\.[0-9]+\.[0-9]+|\1v$version|" infra/k8s/deployment.yaml
rm -f infra/k8s/deployment.yaml.bak

echo "Updated VERSION -> $version"
echo "Updated infra/k8s/deployment.yaml image tag -> v$version"
echo "Next: update CHANGELOG.md and create tag/release when ready"