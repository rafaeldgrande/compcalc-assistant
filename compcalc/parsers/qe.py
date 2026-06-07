"""Quantum ESPRESSO output parsing (Phase 2 stub).

Planned behavior:
- parse(path): reuse ``ase.io.read(path, format='espresso-out')`` for total energy,
  forces, stress, and final geometry; add regex extraction for SCF accuracy history,
  number of iterations, Fermi energy, and total magnetization.
- check_success(path): True iff the run reached "JOB DONE."; detect common failures
  (convergence NOT achieved, "Error in routine", "%%%%" tracebacks, wall-time kill,
  S matrix not positive definite, etc.) and return them in diagnostics.
- suggest_fix(diagnostics): map known failure signatures to remedies (raise
  electron_maxstep, lower mixing_beta, increase ecutwfc/ecutrho, denser k-grid,
  smearing/degauss for metals) and optionally route through the RAG engine.
"""
from __future__ import annotations

_NOT_IMPL = "QE output parsing is a Phase 2 feature (not yet implemented)."


def parse(path: str) -> dict:
    raise NotImplementedError(_NOT_IMPL)


def check_success(path: str):
    raise NotImplementedError(_NOT_IMPL)


def suggest_fix(diagnostics: dict) -> str:
    raise NotImplementedError(_NOT_IMPL)
