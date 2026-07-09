# Cloud-Native 5G RAN Intelligence Platform — developer tasks.
#
# Polyglot monorepo. Targets DETECT which components exist (by manifest) and run
# only those, so this file stays green at M0 (docs-only) and grows as milestones
# land. Present-component checks fail loudly; absent components are skipped.
# Python tooling/docs deps live in pyproject.toml (uv dependency-groups).

.DEFAULT_GOAL := help
SHELL := /bin/bash

# --- component detection (manifest-based, safe when nothing is built yet) ---
HAS_GO   := $(shell command -v go    >/dev/null 2>&1 && find services -name go.mod         2>/dev/null | grep -q . && echo 1)
HAS_PY   := $(shell command -v uv    >/dev/null 2>&1 && find python   -name pyproject.toml 2>/dev/null | grep -q . && echo 1)
HAS_NODE := $(shell command -v pnpm  >/dev/null 2>&1 && find apps     -name package.json   2>/dev/null | grep -q . && echo 1)
HAS_RUST := $(shell command -v cargo >/dev/null 2>&1 && find crates   -name Cargo.toml     2>/dev/null | grep -q . && echo 1)
HAS_UV   := $(shell command -v uv >/dev/null 2>&1 && echo 1)

.PHONY: help
help: ## Show this help
	@grep -E '^[a-zA-Z0-9_.-]+:.*?## ' $(MAKEFILE_LIST) | sort | \
		awk 'BEGIN{FS=":.*?## "}{printf "  \033[36m%-14s\033[0m %s\n", $$1, $$2}'

.PHONY: install
install: ## Install repo tooling (uv) + deps for present components
	@if [ "$(HAS_UV)" = 1 ]; then uv sync --all-groups; else echo "skip repo tooling (install uv: https://docs.astral.sh/uv/)"; fi
	@if [ "$(HAS_NODE)" = 1 ]; then cd apps && pnpm install; else echo "skip node (no apps/**/package.json or pnpm)"; fi
	@if [ "$(HAS_PY)" = 1 ]; then cd python && uv sync; else echo "skip python pkg (no python/**/pyproject.toml)"; fi
	@if [ "$(HAS_GO)" = 1 ]; then cd services && go mod download; else echo "skip go (no services/**/go.mod or go)"; fi
	@if [ "$(HAS_RUST)" = 1 ]; then cd crates && cargo fetch; else echo "skip rust (no crates/**/Cargo.toml or cargo)"; fi

.PHONY: fmt
fmt: ## Format present components
	@if [ "$(HAS_GO)" = 1 ]; then cd services && gofmt -w .; else echo "skip go fmt"; fi
	@if [ "$(HAS_PY)" = 1 ]; then cd python && uv run ruff format .; else echo "skip python fmt"; fi
	@if [ "$(HAS_NODE)" = 1 ]; then cd apps && pnpm exec prettier -w .; else echo "skip node fmt"; fi
	@if [ "$(HAS_RUST)" = 1 ]; then cd crates && cargo fmt; else echo "skip rust fmt"; fi

.PHONY: lint
lint: ## Lint present components
	@if [ "$(HAS_GO)" = 1 ]; then cd services && go vet ./...; else echo "skip go lint"; fi
	@if [ "$(HAS_PY)" = 1 ]; then cd python && uv run ruff check .; else echo "skip python lint"; fi
	@if [ "$(HAS_NODE)" = 1 ]; then cd apps && pnpm run lint; else echo "skip node lint"; fi
	@if [ "$(HAS_RUST)" = 1 ]; then cd crates && cargo clippy --all-targets -- -D warnings; else echo "skip rust lint"; fi

.PHONY: typecheck
typecheck: ## Typecheck TS/Python where present
	@if [ "$(HAS_NODE)" = 1 ]; then cd apps && pnpm run typecheck; else echo "skip ts typecheck"; fi
	@if [ "$(HAS_PY)" = 1 ]; then cd python && uv run mypy src; else echo "skip py typecheck"; fi

.PHONY: test
test: ## Run unit tests for present components
	@if [ "$(HAS_GO)" = 1 ]; then cd services && go test ./...; else echo "skip go test"; fi
	@if [ "$(HAS_PY)" = 1 ]; then cd python && uv run pytest -q; else echo "skip python test"; fi
	@if [ "$(HAS_NODE)" = 1 ]; then cd apps && pnpm test; else echo "skip node test"; fi
	@if [ "$(HAS_RUST)" = 1 ]; then cd crates && cargo test; else echo "skip rust test"; fi

.PHONY: build
build: ## Build present components
	@if [ "$(HAS_GO)" = 1 ]; then cd services && go build ./...; else echo "skip go build"; fi
	@if [ "$(HAS_NODE)" = 1 ]; then cd apps && pnpm run build; else echo "skip node build"; fi
	@if [ "$(HAS_RUST)" = 1 ]; then cd crates && cargo build --release; else echo "skip rust build"; fi

.PHONY: scan-secrets
scan-secrets: ## Scan tracked files for obvious secrets
	@bash scripts/scan_secrets.sh

.PHONY: hooks
hooks: ## Install & run pre-commit hooks on all files
	@if [ "$(HAS_UV)" = 1 ]; then uv run pre-commit run --all-files; elif command -v pre-commit >/dev/null 2>&1; then pre-commit run --all-files; else echo "skip hooks (run: make install, or pipx install pre-commit)"; fi

.PHONY: bump
bump: ## Bump version (usage: make bump PART=patch|minor|major)
	@if [ "$(HAS_UV)" = 1 ]; then uv run bump-my-version bump $(PART); else echo "skip bump (run: make install)"; fi

.PHONY: docs
docs: ## Build Sphinx docs (uv --group docs, else system sphinx-build)
	@if [ "$(HAS_UV)" = 1 ]; then uv run --group docs sphinx-build -q -b html docs docs/_build/html && echo "docs -> docs/_build/html"; elif command -v sphinx-build >/dev/null 2>&1; then sphinx-build -q -b html docs docs/_build/html && echo "docs -> docs/_build/html"; else echo "skip docs (run: make install)"; fi

.PHONY: ci
ci: scan-secrets lint typecheck test ## Run the checks CI runs (present components only)
	@echo "ci: ok"

.PHONY: gen
gen: ## Generate API client/stubs from OpenAPI (M1+)
	@echo "gen: implemented in M1 (oapi-codegen + openapi-typescript from packages/contracts)"

.PHONY: local-up
local-up: ## Start local kind/k3d cluster + deploy (M1+)
	@echo "local-up: implemented in M1 (kind + Helm)"

.PHONY: local-down
local-down: ## Tear down local cluster (M1+)
	@echo "local-down: implemented in M1"

.PHONY: deploy
deploy: ## Deploy to a provider env (opt-in, cost-guarded; M6+)
	@echo "deploy: implemented in M6 (Helm + Terraform envs/{oci,aws,gcp})"

.PHONY: destroy
destroy: ## Destroy a deployed env (M6+)
	@echo "destroy: implemented in M6"
