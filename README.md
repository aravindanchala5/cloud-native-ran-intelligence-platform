# Cloud-Native 5G RAN Intelligence Platform

Decision-support for building a greenfield, cloud-native 5G Radio Access Network
(RAN) — from market & spectrum planning and capacity dimensioning, through RF and
cloud-native design, to deployment readiness, rollout-risk prediction,
canary/rollback, site acceptance, cost/TCO, and backup-site resilience — with an
ML layer behind each decision, over a synthetic RAN digital twin.

> In active development. All data is synthetic and non-proprietary.

## What it does

- Generates a **synthetic RAN digital twin** (markets → spectrum → sites →
  sectors → cells) from deterministic seeds.
- **Dimensions capacity** (spectrum + demand → sites required) for major US metros.
- Designs **RF and cloud-native architecture** (coverage, sectorization,
  PCI/neighbor planning, edge-tier placement).
- Gates deployments with **readiness** and **site-acceptance (ATP)** checks.
- Predicts **rollout risk** and simulates **canary/rollback** — human-approved,
  auditable, and reversible.
- Ranks **backup sites** for resilience and analyzes **cost/TCO**.

## In plain English

Building a nationwide 5G network from scratch means choosing which cities to
build, sizing spectrum and towers, designing coverage and the cloud, installing
the software, and switching it on safely. This project recreates that journey as
a safe, simulated "mission control" (synthetic data only), with an AI co-pilot
behind each build decision.

## Architecture

Operator console (Next.js / React / TypeScript) · control-plane APIs (Go) ·
intelligence layer (Python) · systems utilities (Rust) · synthetic digital twin +
feature store · Kubernetes / Helm / Terraform. Full details in the
[documentation](docs/).

## Repository layout

```text
apps/console   operator console (Next.js)
services/      control-plane API (Go)
python/        intelligence layer + synthetic twin + ML (ranintel)
crates/        Rust hot-path utilities
packages/      OpenAPI / JSON-Schema contracts + generated TS SDK
deploy/        Helm charts + local kind/k3d cluster
infra/         Terraform modules + cloud provider environments
docs/          Sphinx documentation
```

## Local development

Install the toolchain pinned in `.tool-versions` (uv, Node/pnpm, Go), then:

```bash
make help      # list tasks
make install   # install tooling + component dependencies
make ci        # secret scan + lint + typecheck + test
make hooks     # run pre-commit hooks across the repo
make docs      # build the Sphinx documentation
```

## Live demo & deployment

- **Live demo:** an always-on, interactive build runs free on an Oracle Cloud
  Always-Free Ampere A1 instance (k3s) behind Cloudflare, linked from
  [aravindanchala.com](https://aravindanchala.com). It is engineered for bursty
  traffic — edge caching, a precomputed baseline, rate limiting, and graceful
  degradation to a read-only cached mode under load.
- **Self-host at scale:** the same containers + Helm charts deploy to any managed
  Kubernetes — Oracle OKE by default, AWS EKS / GCP GKE drop-in (provider
  specifics live in `infra/terraform/envs/*`) — cost-guarded and destroyable.

## Data, confidentiality & attribution

- **Clean-room & synthetic data only.** No real employer, vendor, operator, or
  customer data, no PII, and no production identifiers, designs, code, or configs.
  Inspired by production experience; not a recreation of, affiliated with, or
  endorsed by any employer or vendor.
- **Trademarks** (e.g., DISH, EchoStar, AWS) are the property of their respective
  owners, used nominatively; no affiliation or endorsement is implied.
- **Standards & public data:** 3GPP, O-RAN Alliance / ETSI, and TM Forum specs
  are cited by identifier/concept and not reproduced; FCC and U.S. Census
  materials are used as public-domain data.
- **Patents:** references describe the author's own publicly filed patents, by
  title, for domain credibility only; no patented method is implemented.

## Security & secrets

No secrets are stored in this repository; configuration uses environment
variables (see `.env.example`) and secrets managers at runtime. Deployment actions
require human approval, are audit-logged, and are reversible.

## License

[MIT](LICENSE) © 2026 Aravind Anchala.
