# Example: generate a BerkeleyGW epsilon.inp

```bash
python scripts/query.py --code bgw \
  "Generate an epsilon.inp for a TMD monolayer similar to my NV-center GW workflow, \
   with a screened cutoff around 10 Ry. List which WFN files it expects."
```

The assistant pulls your existing BGW inputs (`data/inputs/bgw/NVcenter_epsilon.inp`,
`..._sigma.inp`) and notes the file-linking and grid-consistency requirements between the
QE wavefunction step and the epsilon/sigma steps.
