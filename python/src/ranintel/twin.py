"""Deterministic synthetic site generator (seed-driven; synthetic data only)."""

from __future__ import annotations

import random

from ranintel.schemas import Site, SiteKpis


def generate_sites(seed: int, market: str, n: int) -> list[Site]:
    """Generate ``n`` synthetic sites for a market; identical output for a given seed."""
    rng = random.Random(seed)
    prefix = (market[:3] or "MKT").upper()
    sites: list[Site] = []
    for i in range(n):
        config_complete = rng.random() > 0.05
        dependencies_ok = rng.random() > 0.05
        config_drift = rng.random() < 0.10
        kpis = SiteKpis(
            rrc_setup_success_rate=round(rng.uniform(0.965, 0.999), 4),
            call_drop_rate=round(rng.uniform(0.001, 0.02), 4),
            handover_success_rate=round(rng.uniform(0.96, 0.999), 4),
            prb_utilization=round(rng.uniform(0.20, 0.85), 4),
            dl_throughput_mbps=round(rng.uniform(40.0, 400.0), 2),
        )
        sites.append(
            Site(
                id=f"{prefix}-{i:04d}",
                market=market,
                config_complete=config_complete,
                dependencies_ok=dependencies_ok,
                config_drift=config_drift,
                kpis=kpis,
            )
        )
    return sites
