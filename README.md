# UK Transport Disruption & Cause Analysis Dashboard

A practical monorepo for analyzing UK transport disruptions and their causes, with a FastAPI backend, Next.js frontend, PostgreSQL, Redis, Terraform infra, and GitHub Actions CI.

## Stack
- Backend: FastAPI (Python)
- Frontend: Next.js (React)
- Data: PostgreSQL, Redis
- Infra: Terraform (AWS)
- CI/CD: GitHub Actions

## Repository Layout
- `backend/` FastAPI app, data ingestion, workers, tests
- `frontend/` Next.js app
- `infra/` Terraform modules and environment folders
- `docs/` project and architecture docs
- `scripts/` local setup and developer scripts
- `.github/workflows/` CI workflows

## Quick Start
1. Copy env template:
   ```bash
   cp .env.example .env
   ```
2. Bootstrap local dependencies:
   ```bash
   make bootstrap
   ```
3. Start local stack with Docker Compose:
   ```bash
   make dev-up
   ```
4. Open:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Common Commands
- `make bootstrap` Install backend/frontend dependencies
- `make dev-up` Start local services
- `make dev-down` Stop local services
- `make logs` Tail compose logs
- `make lint` Run backend + frontend lint checks

## Environment
All defaults are in `.env.example`. Keep secrets out of git and use `.env` locally.

## Notes
- `docker-compose.yml` runs PostgreSQL and Redis, plus app containers for easy onboarding.
- Terraform environment entrypoints live in `infra/envs/{dev,staging,prod}`.
