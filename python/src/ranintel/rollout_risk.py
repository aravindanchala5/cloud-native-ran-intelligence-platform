"""Baseline rollout-risk scorer: explainable, weighted signals (0..1).

This is the deliberately simple baseline; the calibrated flagship model replaces
it later while keeping the same input/output contract.
"""

from __future__ import annotations

from ranintel.schemas import RolloutRiskScore, Site


def score_rollout_risk(site: Site) -> RolloutRiskScore:
    risk = 0.0
    reasons: list[str] = []
    if site.config_drift:
        risk += 0.40
        reasons.append("config drift (+0.40)")
    if not site.config_complete:
        risk += 0.30
        reasons.append("config incomplete (+0.30)")
    if not site.dependencies_ok:
        risk += 0.20
        reasons.append("dependency not ready (+0.20)")
    if site.kpis.prb_utilization > 0.75:
        risk += 0.15
        reasons.append("high PRB utilization (+0.15)")
    if site.kpis.call_drop_rate > 0.01:
        risk += 0.15
        reasons.append("elevated call drop (+0.15)")
    return RolloutRiskScore(site_id=site.id, risk=round(min(risk, 1.0), 4), reasons=reasons)
