from __future__ import annotations

from ranintel.capacity import dimension, sector_capacity_mbps
from ranintel.schemas import CapacityAssumptions, Market
from ranintel.spectrum import default_band_plan


def test_sector_capacity_positive() -> None:
    assert sector_capacity_mbps(default_band_plan()) > 0


def test_dimension_required_is_max_of_capacity_and_coverage() -> None:
    market = Market(name="M", population=1_000_000, area_km2=500.0)
    plan = dimension(market, default_band_plan(), CapacityAssumptions())
    assert plan.sites_required == max(plan.sites_by_capacity, plan.sites_by_coverage)
    assert plan.limiting_factor in {"capacity", "coverage"}
    assert plan.demand_bh_mbps > 0
