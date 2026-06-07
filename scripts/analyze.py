#!/usr/bin/env python
"""Analyze a calculation output: extract data, check success, suggest fixes.

PHASE 2 — the parsers are scaffolded but not yet implemented (see
compcalc/parsers/ and the README roadmap). This CLI wires them up so the
interface is settled.

Usage (once implemented):
    python scripts/analyze.py scf.out
    python scripts/analyze.py --code bgw sigma.out
    python scripts/analyze.py --suggest log.lammps
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from compcalc.parsers import get_parser  # noqa: E402

# Map file-name hints to a code when --code is not given.
_HINTS = {
    "qe": ("scf.out", "pw.out", "ph.out", "nscf.out", "relax.out", "qe.out"),
    "bgw": ("epsilon.out", "sigma.out", "kernel.out", "absorption.out", "sigma_hp.log"),
    "lammps": ("log.lammps", "lmp.out", "dump"),
}


def detect_code(path: str) -> str:
    name = Path(path).name.lower()
    for code, hints in _HINTS.items():
        if any(h in name for h in hints):
            return code
    return "qe"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path", help="path to an output file")
    ap.add_argument("--code", choices=["qe", "bgw", "lammps"], default=None)
    ap.add_argument("--suggest", action="store_true",
                    help="also propose corrections for any detected problems")
    args = ap.parse_args()

    code = args.code or detect_code(args.path)
    parser = get_parser(code)
    print(f"Analyzing {args.path} as {code.upper()} output...")

    ok, diagnostics = parser.check_success(args.path)
    print(f"Success: {ok}")
    print(f"Diagnostics: {diagnostics}")
    print(f"Extracted: {parser.parse(args.path)}")
    if args.suggest and not ok:
        print("\nSuggested fix:\n" + parser.suggest_fix(diagnostics))


if __name__ == "__main__":
    main()
