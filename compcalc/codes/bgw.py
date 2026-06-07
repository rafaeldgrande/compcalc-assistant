"""BerkeleyGW domain context."""

SYSTEM_PROMPT = """\
BERKELEYGW context:
- Workflow: DFT (QE) -> wavefunctions -> epsilon.inp (dielectric matrix) ->
  sigma.inp (GW self-energy) -> kernel.inp + absorption.inp (BSE optical spectra).
- Energy cutoffs are in Rydberg: epsilon_cutoff (screened Coulomb) in epsilon.inp,
  screened_coulomb_cutoff / bare_coulomb_cutoff in sigma.inp.
- Key knobs: number_bands, number of valence/conduction bands, q-grid / k-grid that
  must be consistent with the underlying QE calculation, frequency_dependence
  (0 = COHSEX/static, 2 = full-frequency / contour-deformation).
- File linking matters: WFN, WFNq, WFN_inner, WFN_fi, WFNq_fi, RHO, eps0mat/epsmat are
  produced/consumed across steps; flag which files each input expects.
- absorption.inp / kernel.inp need consistent coarse and fine k-grids and the same band
  windows as sigma.
- Convergence parameters (bands, cutoff, q-points) are the usual pain points — match the
  user's retrieved past inputs for similar TMD/2D systems where possible.
- Always note that file paths and grid consistency with the QE step must be verified by
  the user.
"""
