"""BerkeleyGW output parsing (Phase 2 stub).

ASE does not support BerkeleyGW, so parsing here is custom.

Planned behavior:
- parse(path): extract QP energy corrections and Eqp from sigma_hp.log / sigma.out,
  the head of the dielectric matrix from epsilon.out, and exciton energies/oscillator
  strengths from absorption (eigenvalues.dat / absorption_*.dat).
- check_success(path): confirm normal termination and grid/band consistency between
  steps; flag missing or mismatched WFN/eps files and unconverged frequency grids.
- suggest_fix(diagnostics): map failures to remedies (increase number_bands or
  epsilon_cutoff, fix k/q-grid consistency with the QE step, correct file linking).
"""
from __future__ import annotations

_NOT_IMPL = "BerkeleyGW output parsing is a Phase 2 feature (not yet implemented)."


def parse(path: str) -> dict:
    raise NotImplementedError(_NOT_IMPL)


def check_success(path: str):
    raise NotImplementedError(_NOT_IMPL)


def suggest_fix(diagnostics: dict) -> str:
    raise NotImplementedError(_NOT_IMPL)
