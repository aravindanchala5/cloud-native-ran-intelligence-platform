"""Capacity dimensioning: spectrum + demand -> sites required (worked example)."""

from __future__ import annotations

import math

from ranintel.schemas import Band, CapacityAssumptions, CapacityPlan, Market


def sector_capacity_mbps(bands: list[Band]) -> float:
    """DL busy-hour sector capacity summed across bands."""
    return sum(b.bandwidth_dl_mhz * b.spectral_efficiency_bps_hz * b.dl_duty for b in bands)


def dimension(
    market: Market,
    bands: list[Band],
    assumptions: CapacityAssumptions | None = None,
) -> CapacityPlan:
    a = assumptions or CapacityAssumptions()
    site_capacity = sector_capacity_mbps(bands) * a.sectors_per_site
    demand = (
        market.population * a.subscriber_share * a.busy_hour_active_ratio * a.per_user_bh_mbps
    )
    sites_by_capacity = math.ceil(demand / site_capacity) if site_capacity > 0 else 0
    cell_area = math.pi * (a.cell_radius_km**2)
    sites_by_coverage = math.ceil(market.area_km2 / cell_area) if cell_area > 0 else 0
    sites_required = max(sites_by_capacity, sites_by_coverage)
    limiting_factor = "capacity" if sites_by_capacity >= sites_by_coverage else "coverage"
    return CapacityPlan(
        market=market.name,
        site_capacity_mbps=round(site_capacity, 2),
        demand_bh_mbps=round(demand, 2),
        sites_by_capacity=sites_by_capacity,
        sites_by_coverage=sites_by_coverage,
        sites_required=sites_required,
        limiting_factor=limiting_factor,
    )
