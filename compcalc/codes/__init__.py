"""Per-code domain context: detect which code a query targets and supply a
code-specific system-prompt fragment."""
from __future__ import annotations

from . import bgw, lammps, qe

_MODULES = {"qe": qe, "bgw": bgw, "lammps": lammps}

# Keyword groups checked most-specific first so e.g. a GW query about a QE-derived
# system is still routed to BerkeleyGW context.
_KEYWORDS = {
    "lammps": ("lammps", "pair_style", "pair_coeff", "fix nvt", "fix npt",
               "dump", "lmp.in", "log.lammps", "molecular dynamics", "stillinger"),
    "bgw": ("berkeleygw", "epsilon.inp", "sigma.inp", "kernel.inp", "absorption.inp",
            " gw", "bse", "bethe-salpeter", "screened", "epsilon cutoff", "sigma"),
    "qe": ("pw.x", "pw.in", "scf.in", "quantum espresso", "ph.x", "dfpt", "nscf",
           "&control", "&system", "ecutwfc", "pseudopotential"),
}


def detect_code(text: str) -> str:
    t = " " + text.lower()
    for code in ("lammps", "bgw", "qe"):
        if any(k in t for k in _KEYWORDS[code]):
            return code
    return "qe"  # sensible default for materials inputs


def system_prompt_for(code: str) -> str:
    mod = _MODULES.get(code)
    return mod.SYSTEM_PROMPT if mod else ""
