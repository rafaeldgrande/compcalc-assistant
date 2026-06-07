# CompCalc Assistant — build log

## Plan
Local RAG assistant for QE / BerkeleyGW / LAMMPS. Phase 1 = input generation; output
analysis documented + scaffolded for Phase 2. Everything heavy lives on the external HD
(internal disk nearly full). Pluggable Ollama/Claude backend. Portfolio repo.

## Phase 1 — done
- [x] conda env on external HD (`/Volumes/HD_WORK/assistent_LLM/env`, Python 3.11)
- [x] Ollama installed; `~/.ollama/models` symlinked to external HD (reclaimed 778 MB)
- [x] Python deps installed (llama-index, chromadb, ollama, anthropic, ase, ...)
- [x] Repo scaffold matching the README structure
- [x] Pluggable LLM/embedding backends (`compcalc/llm.py`)
- [x] Config loader with `config.local.yaml` overrides (`compcalc/config.py`)
- [x] Index build/load over data/ + QE docs (`compcalc/index.py`)
- [x] Code-aware query engine + per-code prompts (`compcalc/engine.py`, `compcalc/codes/`)
- [x] CLIs: `ingest.py`, `query.py`, `analyze.py`
- [x] Seeded `data/inputs/` with real QE/BGW/LAMMPS inputs (private, gitignored)
- [x] README (incl. Output Analysis section), examples, .gitignore
- [ ] Pull models (`nomic-embed-text`, `llama3.2`) — in progress
- [ ] Verify: `ingest.py` builds the index
- [ ] Verify: `query.py` returns a sensible input
- [ ] git init + initial commit
- [ ] (on user's go-ahead) create public GitHub repo

## Phase 2 — output analysis (scaffolded only)
- [ ] Implement `compcalc/parsers/{qe,bgw,lammps}.py` (`parse` / `check_success` / `suggest_fix`)
- [ ] Reuse `ase.io.read` for QE/LAMMPS; custom regex for convergence/errors and BGW
- [ ] Flesh out `scripts/analyze.py` output formatting

## Notes for Claude
- Backend is config-driven; default Ollama, swap to `anthropic` for higher quality.
- Models are stored on the external HD via the `~/.ollama/models` symlink — the external
  HD must be mounted.

## Review
(to be filled after verification)
