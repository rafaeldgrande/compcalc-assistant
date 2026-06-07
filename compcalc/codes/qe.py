"""Quantum ESPRESSO domain context."""

SYSTEM_PROMPT = """\
QUANTUM ESPRESSO context:
- Inputs are Fortran namelists (&CONTROL, &SYSTEM, &ELECTRONS, optionally &IONS, &CELL)
  followed by cards (ATOMIC_SPECIES, ATOMIC_POSITIONS, K_POINTS, CELL_PARAMETERS).
- Energies/cutoffs are in Rydberg (ecutwfc, ecutrho). ecutrho defaults to 4*ecutwfc for
  norm-conserving and should be ~8-12*ecutwfc for ultrasoft/PAW.
- Common calculation types: 'scf', 'nscf', 'bands', 'relax', 'vc-relax', 'md'.
- For monolayers/2D: large vacuum along c, K_POINTS often gamma-centered N x N x 1,
  assume_isolated where appropriate.
- Spin-orbit coupling needs noncolin=.true. and lspinorb=.true. with fully relativistic
  pseudopotentials.
- pw.x for SCF/NSCF/relax; ph.x for DFPT phonons; pp.x for post-processing densities.
- Always flag that pseudopotential filenames, pseudo_dir, prefix, and outdir are
  user-/system-specific and must be set by the user.
- Prefer matching the cutoffs, k-grids, and pseudopotential choices found in the user's
  retrieved past inputs for the same or similar systems.
"""
