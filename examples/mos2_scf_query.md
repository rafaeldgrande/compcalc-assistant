# Example: generate a Quantum ESPRESSO SCF input

```bash
python scripts/query.py \
  "Write a pw.x SCF input for monolayer MoS2 with PBE, 6x6x1 gamma-centered k-grid, \
   60 Ry wavefunction cutoff, and a large vacuum along c. Match my previous MoS2 setup."
```

The assistant retrieves your past MoS2 inputs (`data/inputs/qe/MoS2_scf.in`) and the QE
documentation, then emits a `&CONTROL/&SYSTEM/&ELECTRONS` namelist plus
`ATOMIC_SPECIES`, `ATOMIC_POSITIONS`, and `K_POINTS` cards — flagging the
pseudopotential names, `pseudo_dir`, `prefix`, and `outdir` for you to set.

Add `--sources` to see which files informed the answer.
