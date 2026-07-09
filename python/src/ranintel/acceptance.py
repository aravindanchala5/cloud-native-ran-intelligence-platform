"""Site acceptance (ATP) against a configurable KPI envelope (illustrative defaults)."""

from __future__ import annotations

from ranintel.schemas import AcceptanceResult, Site

MIN_RRC_SETUP_SR = 0.99
MAX_CALL_DROP = 0.01
MIN_HO_SR = 0.98


def accept(site: Site) -> AcceptanceResult:
    failed: list[str] = []
    k = site.kpis
    if k.rrc_setup_success_rate < MIN_RRC_SETUP_SR:
        failed.append("RRC setup SR < 99%")
    if k.call_drop_rate > MAX_CALL_DROP:
        failed.append("call drop > 1%")
    if k.handover_success_rate < MIN_HO_SR:
        failed.append("HO success < 98%")
    return AcceptanceResult(site_id=site.id, accepted=not failed, failed_checks=failed)
