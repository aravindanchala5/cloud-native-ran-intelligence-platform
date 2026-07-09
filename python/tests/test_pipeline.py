from __future__ import annotations

from ranintel.pipeline import run_slice


def test_deterministic_same_seed() -> None:
    a = run_slice(seed=7, sites=30).model_dump(exclude={"audit"})
    b = run_slice(seed=7, sites=30).model_dump(exclude={"audit"})
    assert a == b


def test_summary_invariants() -> None:
    s = run_slice(seed=42, sites=50)
    assert s.sites_total == 50
    assert 0 <= s.sites_ready <= s.sites_total
    assert 0 <= s.sites_accepted <= s.sites_total
    assert 0.0 <= s.acceptance_rate <= 1.0
    assert 0.0 <= s.mean_rollout_risk <= 1.0
    assert s.capacity.sites_required >= 1
