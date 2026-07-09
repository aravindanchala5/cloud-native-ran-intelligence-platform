Architecture
============

The platform is a non-real-time intelligence and control plane over a synthetic
5G RAN digital twin. It does not run a live radio network; it models the planning,
deployment, and acceptance workflow and layers machine learning on each step. All
data is synthetic and non-proprietary.

Layers
------

- **Operator console** (Next.js / React / TypeScript): dashboards and workbenches;
  all views clearly labelled as synthetic.
- **Control-plane APIs** (Go): typed REST (from OpenAPI) for planning, topology,
  readiness, rollout, acceptance, and cost, with server-side authorization, an
  append-only audit trail, and human-approval gates for risky actions.
- **Intelligence layer** (Python, package ``ranintel``): the synthetic twin plus
  the models for demand/capacity, coverage, rollout risk, acceptance, and
  backup-site ranking. Models are explainable, baseline-first, and evaluated.
- **Systems utilities** (Rust): deterministic hot-path operations (config diff,
  topology hashing, geospatial/coverage scoring) exposed to the other layers.
- **Data & feature platform**: the digital-twin state, a feature store, versioned
  datasets, and a model registry with an evaluation gate.
- **O-Cloud / platform**: Docker, Kubernetes (kind/k3d locally), Helm, and
  Terraform.

Repository layout
-----------------

.. code-block:: text

   apps/console   operator console (Next.js)
   services/      control-plane API (Go)
   python/        intelligence layer + synthetic twin + ML (ranintel)
   crates/        Rust hot-path utilities
   packages/      OpenAPI / JSON-Schema contracts + generated TS SDK
   deploy/        Helm charts + local kind/k3d cluster
   infra/         Terraform modules + cloud provider environments
   docs/          this documentation

End-to-end flow
---------------

Each step's output feeds the next, and operator decisions feed back into training:

targets → market & spectrum plan → capacity dimensioning (sites, radii) → RF plan
(coverage, PCI/neighbor, interference) → cloud-native design (placement, transport,
timing) → provisioned network functions + golden config → commissioning →
readiness gate → risk-scored rollout → canary → verification → site acceptance →
backup-site plan.

Standards alignment
-------------------

Terminology follows the O-RAN Alliance (SMO, Non-RT/Near-RT RIC, O1/A1/E2/O2) and
3GPP (KPI framework TS 28.554/28.552; capacity targets TR 38.913) as conceptual
alignment, not a conformance claim. The platform models the non-real-time
management and analytics plane; it does not implement a conformant RIC or any
L1/L2 real-time scheduling.

Deployment
----------

The application is cloud-agnostic: containers plus Helm charts, with provider
specifics isolated to ``infra/terraform/envs/*``. A free, always-on demo runs on
an Oracle Cloud Always-Free instance behind Cloudflare; the same charts deploy to
any managed Kubernetes (Oracle OKE, AWS EKS, GCP GKE) for self-hosting at scale.
