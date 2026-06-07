#!/usr/bin/env python
"""Query the assistant to generate or explain a QE / BGW / LAMMPS input.

Usage:
    python scripts/query.py "Write a pw.x SCF input for monolayer MoS2, PBE, 60 Ry"
    python scripts/query.py --code bgw "Generate a sigma.inp for a TMD monolayer"
    python scripts/query.py --sources "What epsilon cutoff did I use for WSe2?"
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from compcalc.config import load_config  # noqa: E402
from compcalc.engine import CompCalcEngine  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("query", help="natural-language request")
    ap.add_argument("--code", choices=["qe", "bgw", "lammps"], default=None,
                    help="force a code context instead of auto-detecting")
    ap.add_argument("--sources", action="store_true",
                    help="print the retrieved source snippets")
    ap.add_argument("--config", default=None, help="path to a config file")
    args = ap.parse_args()

    cfg = load_config(args.config)
    engine = CompCalcEngine.load(cfg)
    response = engine.query(args.query, code=args.code)

    print(response)
    if args.sources:
        print("\n--- retrieved sources ---")
        for i, node in enumerate(getattr(response, "source_nodes", []), 1):
            src = node.metadata.get("file_path", node.metadata.get("file_name", "?"))
            print(f"[{i}] score={node.score:.3f}  {src}")


if __name__ == "__main__":
    main()
