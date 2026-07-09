from __future__ import annotations

from ranintel.twin import generate_sites


def _dump(seed: int) -> list[dict[str, object]]:
    return [s.model_dump() for s in generate_sites(seed, "Metro-1", 20)]


def test_twin_is_deterministic_for_a_seed() -> None:
    assert _dump(7) == _dump(7)


def test_twin_varies_by_seed() -> None:
    assert _dump(1) != _dump(2)


def test_twin_count_and_ids() -> None:
    sites = generate_sites(42, "Metro-1", 5)
    assert len(sites) == 5
    assert sites[0].id == "MET-0000"
