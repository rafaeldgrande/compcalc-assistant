"""LAMMPS output parsing (Phase 2 stub).

Planned behavior:
- parse(path): parse thermo tables from log.lammps into arrays (step, temp, pe, ke,
  press, ...); reuse ``ase.io.read`` for dump trajectories to recover geometries.
- check_success(path): confirm the run completed (no "ERROR:" lines, expected number of
  timesteps reached, "Total wall time" present); detect lost atoms, bad dynamics
  (NaN energies), and neighbor-list overflows.
- suggest_fix(diagnostics): map failures to remedies (reduce timestep, fix pair_coeff
  element ordering, adjust neighbor skin/bins, relax/minimize before dynamics).
"""
from __future__ import annotations

_NOT_IMPL = "LAMMPS output parsing is a Phase 2 feature (not yet implemented)."


def parse(path: str) -> dict:
    raise NotImplementedError(_NOT_IMPL)


def check_success(path: str):
    raise NotImplementedError(_NOT_IMPL)


def suggest_fix(diagnostics: dict) -> str:
    raise NotImplementedError(_NOT_IMPL)
