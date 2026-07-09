"""One-market build slice: twin -> capacity -> readiness -> rollout-risk -> acceptance."""

from __future__ import annotations

from statistics import fmean

from ranintel.acceptance import accept
from ranintel.audit import audit_record
from ranintel.capacity import dimension
from ranintel.readiness import check_readiness
from ranintel.rollout_risk import score_rollout_risk
from ranintel.schemas import CapacityAssumptions, Market, RunSummary
from ranintel.spectrum import default_band_plan
from ranintel.twin import generate_sites


def default_market() -> Market:
    return Market(name="Metro-1", population=2_300_000, area_km2=800.0)


def run_slice(
    seed: int = 42,
    market: Market | None = None,
    sites: int = 50,
    assumptions: CapacityAssumptions | None = None,
) -> RunSummary:
    mkt = market or default_market()
    plan = dimension(mkt, default_band_plan(), assumptions)
    generated = generate_sites(seed, mkt.name, sites)

    audit = [audit_record("generate", mkt.name, f"{len(generated)} sites, seed={seed}")]
    ready = sum(1 for s in generated if check_readiness(s).ready)
    risks = [score_rollout_risk(s).risk for s in generated]
    accepted = sum(1 for s in generated if accept(s).accepted)
    audit.append(audit_record("accept", mkt.name, f"{accepted}/{len(generated)} accepted"))

    total = len(generated)
    return RunSummary(
        seed=seed,
        market=mkt.name,
        capacity=plan,
        sites_total=total,
        sites_ready=ready,
        sites_accepted=accepted,
        mean_rollout_risk=round(fmean(risks), 4) if risks else 0.0,
        acceptance_rate=round(accepted / total, 4) if total else 0.0,
        audit=audit,
    )
