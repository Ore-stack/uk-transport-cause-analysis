SHELL := /bin/bash

.PHONY: bootstrap dev-up dev-down logs lint backend-lint frontend-lint

bootstrap:
	./scripts/bootstrap.sh

dev-up:
	./scripts/dev-up.sh

dev-down:
	docker compose down

logs:
	docker compose logs -f --tail=200

lint:
	./scripts/lint-all.sh

backend-lint:
	cd backend && \
		if [ -x .venv/bin/ruff ]; then .venv/bin/ruff check .; \
		elif command -v ruff >/dev/null 2>&1; then ruff check .; \
		else echo "ruff not found"; fi

frontend-lint:
	cd frontend && npm run lint
