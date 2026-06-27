#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

echo "[lint] Running backend lint"
if [ -d backend ]; then
  (
    cd backend
    if [ -x .venv/bin/ruff ]; then
      .venv/bin/ruff check .
    elif command -v ruff >/dev/null 2>&1; then
      ruff check .
    else
      echo "[lint] ruff not found, skipping backend lint"
    fi
  )
fi

echo "[lint] Running frontend lint"
if [ -d frontend ] && [ -f frontend/package.json ]; then
  (
    cd frontend
    npm run lint
  )
else
  echo "[lint] frontend/package.json not found, skipping frontend lint"
fi

echo "[lint] Done"
