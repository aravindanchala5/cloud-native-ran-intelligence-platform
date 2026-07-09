"""Typed domain entities (the twin's source of truth). Synthetic data only."""

from __future__ import annotations

from datetime import UTC, datetime

from pydantic import BaseModel, Field


class Band(BaseModel):
    """A spectrum band (illustrative public parameters; not carrier-specific)."""

    name: str
    nr_band: str
    kind: str  # FDD | SDL | TDD
    bandwidth_dl_mhz: float = Field(gt=0)
    spectral_efficiency_bps_hz: float = Field(gt=0)
    dl_duty: float = Field(default=1.0, gt=0, le=1.0)


class Market(BaseModel):
    name: str
    population: int = Field(gt=0)
    area_km2: float = Field(gt=0)


class CapacityAssumptions(BaseModel):
    """Configurable, clearly-labelled dimensioning assumptions."""

    subscriber_share: float = Field(default=0.08, gt=0, le=1)
    busy_hour_active_ratio: float = Field(default=0.10, gt=0, le=1)
    per_user_bh_mbps: float = Field(default=3.0, gt=0)
    sectors_per_site: int = Field(default=3, gt=0)
    cell_radius_km: float = Field(default=1.0, gt=0)


class CapacityPlan(BaseModel):
    market: str
    site_capacity_mbps: float
    demand_bh_mbps: float
    sites_by_capacity: int
    sites_by_coverage: int
    sites_required: int
    limiting_factor: str  # capacity | coverage


class SiteKpis(BaseModel):
    rrc_setup_success_rate: float
    call_drop_rate: float
    handover_success_rate: float
    prb_utilization: float
    dl_throughput_mbps: float


class Site(BaseModel):
    id: str
    market: str
    config_complete: bool
    dependencies_ok: bool
    config_drift: bool
    kpis: SiteKpis


class ReadinessResult(BaseModel):
    site_id: str
    ready: bool
    reasons: list[str]


class RolloutRiskScore(BaseModel):
    site_id: str
    risk: float  # 0..1
    reasons: list[str]


class AcceptanceResult(BaseModel):
    site_id: str
    accepted: bool
    failed_checks: list[str]


class AuditRecord(BaseModel):
    ts: datetime = Field(default_factory=lambda: datetime.now(UTC))
    action: str
    subject: str
    detail: str


class RunSummary(BaseModel):
    seed: int
    market: str
    capacity: CapacityPlan
    sites_total: int
    sites_ready: int
    sites_accepted: int
    mean_rollout_risk: float
    acceptance_rate: float
    audit: list[AuditRecord]
