"""Deployment readiness gate (explainable rules with reason codes)."""

from __future__ import annotations

from ranintel.schemas import ReadinessResult, Site


def check_readiness(site: Site) -> ReadinessResult:
    reasons: list[str] = []
    if not site.config_complete:
        reasons.append("config incomplete")
    if not site.dependencies_ok:
        reasons.append("dependency not ready")
    if site.config_drift:
        reasons.append("config drift from golden")
    return ReadinessResult(site_id=site.id, ready=not reasons, reasons=reasons)
