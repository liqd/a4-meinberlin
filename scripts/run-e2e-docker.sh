#!/bin/bash

# Run the e2e smoke suite inside the same Playwright container image as CI,
# including a uv-managed Python 3.15, so container-only issues are caught
# locally before pushing.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

PLAYWRIGHT_VERSION=$(sed -n 's/^[[:space:]]*"playwright==\([^"]*\)",\{0,1\}$/\1/p' pyproject.toml)
if [[ -z "$PLAYWRIGHT_VERSION" ]]; then
  echo "Could not find a pinned 'playwright==<version>' in pyproject.toml." >&2
  exit 1
fi

PLAYWRIGHT_IMAGE="mcr.microsoft.com/playwright/python:v${PLAYWRIGHT_VERSION}-noble"
TAG="a4-meinberlin-e2e-local:playwright-${PLAYWRIGHT_VERSION}"

echo "Building local e2e image based on $PLAYWRIGHT_IMAGE"
DOCKER_BUILDKIT=1 docker build \
  --build-arg "PLAYWRIGHT_IMAGE=$PLAYWRIGHT_IMAGE" \
  -f .github/ci_e2e/Dockerfile \
  -t "$TAG" \
  .

echo "Running e2e smoke tests in $TAG"
docker run --rm "$TAG"
