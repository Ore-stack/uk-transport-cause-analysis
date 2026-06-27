#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "$ROOT_DIR"

echo "[bootstrap] Setting up project in $ROOT_DIR"

if [ ! -f .env ] && [ -f .env.example ]; then
  cp .env.example .env
  echo "[bootstrap] Created .env from .env.example"
fi

if [ -d backend ]; then
  echo "[bootstrap] Preparing backend"
  cd backend

  if [ ! -d .venv ]; then
    python3 -m venv .venv
  fi

  # shellcheck disable=SC1091
  source .venv/bin/activate
  python -m pip install --upgrade pip

  if [ -f requirements.txt ]; then
    pip install -r requirements.txt
  else
    pip install fastapi "uvicorn[standard]" psycopg[binary] redis sqlalchemy alembic pydantic-settings python-dotenv
  fi

  deactivate || true
  cd "$ROOT_DIR"
fi

if [ -d frontend ]; then
  echo "[bootstrap] Preparing frontend"
  cd frontend
  if [ -f package-lock.json ]; then
    npm ci
  elif [ -f package.json ]; then
    npm install
  else
    echo "[bootstrap] Skipping frontend npm install (no package.json yet)"
  fi
  cd "$ROOT_DIR"
fi

echo "[bootstrap] Done"
