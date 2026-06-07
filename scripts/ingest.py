#!/usr/bin/env python
"""Build or refresh the vector index from data/ and configured extra dirs.

Usage:
    python scripts/ingest.py
    python scripts/ingest.py --config config.local.yaml
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from compcalc.config import load_config, resolve_path  # noqa: E402
from compcalc.index import build_index  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", default=None, help="path to a config file")
    args = ap.parse_args()

    cfg = load_config(args.config)
    print("Ingesting documents... (this calls the Ollama embedding model)")
    _, n = build_index(cfg)
    persist = resolve_path(cfg["index"]["persist_dir"])
    print(f"Done. Indexed {n} document(s). Index persisted at:\n  {persist}")


if __name__ == "__main__":
    main()
