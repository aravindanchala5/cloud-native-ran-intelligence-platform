"""CLI entry point: run the synthetic one-market build slice."""

from __future__ import annotations

import argparse

from ranintel.pipeline import run_slice


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="ranintel",
        description="Synthetic RAN build slice (synthetic data only).",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)
    run = sub.add_parser("run", help="run the one-market build slice")
    run.add_argument("--seed", type=int, default=42)
    run.add_argument("--sites", type=int, default=50)
    args = parser.parse_args(argv)

    if args.cmd == "run":
        summary = run_slice(seed=int(args.seed), sites=int(args.sites))
        print(summary.model_dump_json(indent=2))
        return 0
    return 1
