# Example: set up a LAMMPS NPT run

```bash
python scripts/query.py --code lammps \
  "Write a LAMMPS input for an NPT run of bulk silicon with a Stillinger-Weber potential \
   at 300 K and 1 atm, metal units. Base it on my diamond example."
```

The assistant references your existing LAMMPS scripts (`data/inputs/lammps/diamond_in.run`,
`bench_in.*`) and produces an ordered script (`units` → `read_data` → `pair_style sw` →
`fix npt` → `thermo`/`dump` → `run`), flagging the data file, potential file, and element
ordering in `pair_coeff` as user-supplied.
