# Changelog

All notable changes are documented here. Format follows
[Keep a Changelog](https://keepachangelog.com/). The project is built
milestone-by-milestone (see **Roadmap** in the README).

## [Unreleased]

### Added — M0 Foundation & CI

- Self-documenting monorepo layout (`apps/ services/ crates/ packages/ python/
  deploy/ infra/`) with per-directory purpose docs (no empty code stubs).
- `Makefile` with polyglot, detect-and-run developer tasks (`make help`).
- Baseline GitHub Actions CI (`.github/workflows/ci.yml`) that runs `make ci`.
- Secret-scan gate (`scripts/scan_secrets.sh`) wired into `make ci`.
- Sphinx documentation skeleton (`docs/conf.py`, `docs/index.rst`).
- Python tooling in `pyproject.toml` (uv dependency-groups `docs` + `dev`; ruff
  and mypy config), replacing `docs/requirements.txt`.
- Pre-commit quality gate (`.pre-commit-config.yaml`) and version management
  (`.bumpversion.toml`).
- Toolchain runtime pins (`.tool-versions`).

_Next: M1 — one-city walking skeleton (generate → dimension → readiness →
rollout-risk baseline → ATP acceptance, end-to-end)._
