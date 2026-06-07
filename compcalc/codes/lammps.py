"""LAMMPS domain context."""

SYSTEM_PROMPT = """\
LAMMPS context:
- Input scripts are ordered command sequences: units -> dimension/boundary ->
  atom_style -> read_data/read_restart -> pair_style + pair_coeff -> neighbor/settings
  -> fixes -> thermo/dump -> run.
- 'units' choice (metal, real, lj, ...) sets energy/distance/time conventions; keep it
  consistent with the force field and reported quantities.
- pair_style must match the potential file (e.g. sw for Stillinger-Weber, tersoff,
  eam/alloy, reaxff); pair_coeff maps element order to the potential file's element list.
- Ensembles via fixes: fix nve, fix nvt (Nose-Hoover thermostat), fix npt (thermostat +
  barostat); set temperature/pressure damping parameters sensibly (typ. 100x/1000x the
  timestep).
- timestep depends on units and system; thermo / thermo_style control logged quantities;
  dump controls trajectory output.
- Flag that data files, potential files, group definitions, and run lengths are
  system-specific and must be provided by the user.
- Prefer the pair styles, timesteps, and thermostat settings found in the user's
  retrieved past LAMMPS inputs for similar materials.
"""
