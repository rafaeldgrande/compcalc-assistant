"""Output parsing and job-health checks (Phase 2).

Each code module exposes a common interface:
    parse(path)            -> dict of extracted quantities
    check_success(path)    -> (ok: bool, diagnostics: dict)
    suggest_fix(diagnostics) -> str   # human-readable, LLM/RAG-backed

Where ASE already parses a format (QE, LAMMPS), these wrap ase.io.read rather than
reimplementing parsing; custom logic is reserved for convergence/error states and for
BerkeleyGW (which ASE does not support).

Implementation lands in Phase 2 — see scripts/analyze.py and the README roadmap.
"""
from __future__ import annotations

from . import bgw, lammps, qe

_MODULES = {"qe": qe, "bgw": bgw, "lammps": lammps}


def get_parser(code: str):
    if code not in _MODULES:
        raise ValueError(f"Unknown code {code!r} (expected one of {list(_MODULES)})")
    return _MODULES[code]
