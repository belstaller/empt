# ─── boilerplate project test ─────────────────────────────────────────────────
# Convenience targets for common development tasks.
# Run `make help` to see all available commands.

.PHONY: help install dev-backend dev-frontend lint format type-check test test-backend test-frontend clean

help: ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-22s\033[0m %s\n", $$1, $$2}'

# ── Setup ──────────────────────────────────────────────────────────────────────

install: ## Install all backend and frontend dependencies
	pip install -r requirements.txt
	cd frontend && npm install

# ── Development servers ────────────────────────────────────────────────────────

dev-backend: ## Start the FastAPI development server (port 8000)
	uvicorn src.interfaces.api.main:app --reload --host 0.0.0.0 --port 8000

dev-frontend: ## Start the Next.js development server (port 3000)
	cd frontend && npm run dev

# ── Linting & formatting ───────────────────────────────────────────────────────

lint: ## Lint backend (ruff) and frontend (eslint)
	ruff check src/ tests/
	cd frontend && npm run lint

format: ## Format backend (black) and frontend (prettier)
	black src/ tests/
	cd frontend && npm run format

format-check: ## Check formatting without writing files
	black --check src/ tests/
	cd frontend && npm run format:check

type-check: ## Run mypy (backend) and tsc (frontend)
	mypy src/
	cd frontend && npm run type-check

# ── Testing ───────────────────────────────────────────────────────────────────

test: test-backend test-frontend ## Run all tests

test-backend: ## Run Python test suite
	pytest tests/ -v --cov=src --cov-report=term-missing

test-frontend: ## Run Next.js test suite
	cd frontend && npm run test

# ── Utilities ─────────────────────────────────────────────────────────────────

clean: ## Remove compiled/cache artefacts
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	rm -rf .mypy_cache .ruff_cache .pytest_cache htmlcov .coverage
	rm -rf frontend/.next frontend/out
