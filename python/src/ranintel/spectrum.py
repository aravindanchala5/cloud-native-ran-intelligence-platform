"""Illustrative public 2019-2022 low/mid-band plan (synthetic, configurable)."""

from __future__ import annotations

from ranintel.schemas import Band


def default_band_plan() -> list[Band]:
    return [
        Band(
            name="600 MHz",
            nr_band="n71",
            kind="FDD",
            bandwidth_dl_mhz=15.0,
            spectral_efficiency_bps_hz=1.8,
        ),
        Band(
            name="700 MHz E",
            nr_band="n29",
            kind="SDL",
            bandwidth_dl_mhz=6.0,
            spectral_efficiency_bps_hz=1.6,
        ),
        Band(
            name="AWS-4",
            nr_band="n70",
            kind="FDD",
            bandwidth_dl_mhz=20.0,
            spectral_efficiency_bps_hz=2.0,
        ),
        Band(
            name="AWS-3",
            nr_band="n66",
            kind="FDD",
            bandwidth_dl_mhz=40.0,
            spectral_efficiency_bps_hz=2.0,
        ),
        Band(
            name="3.45 GHz",
            nr_band="n77",
            kind="TDD",
            bandwidth_dl_mhz=100.0,
            spectral_efficiency_bps_hz=6.0,
            dl_duty=0.75,
        ),
    ]
