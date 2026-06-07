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
- [x] Pull models (`nomic-embed-text`, `llama3.2`)
- [x] Verify: `ingest.py` builds the index (128 docs, 70 MB)
- [x] Verify: `query.py` returns a QE input, retrieving from seeded MoS2 inputs + docs
- [x] git init + initial commit (branch `main`, 34 files)
- [x] Public GitHub repo: https://github.com/rafaeldgrande/compcalc-assistant (verified no private data)

## Phase 2 — output analysis (scaffolded only)
- [ ] Implement `compcalc/parsers/{qe,bgw,lammps}.py` (`parse` / `check_success` / `suggest_fix`)
- [ ] Reuse `ase.io.read` for QE/LAMMPS; custom regex for convergence/errors and BGW
- [ ] Flesh out `scripts/analyze.py` output formatting

## Notes for Claude
- Backend is config-driven; default Ollama, swap to `anthropic` for higher quality.
- Models are stored on the external HD via the `~/.ollama/models` symlink — the external
  HD must be mounted.

## Review
Phase 1 is built and verified end-to-end on 2026-06-06:
- Everything heavy is on the external HD; internal disk untouched (models via symlink).
- Ollama Homebrew *formula* was broken (no `llama-server`); the *cask* `ollama-app` works.
- This Mac runs Ollama on CPU (~7 tok/s), so local generation is slow and `llama3.2:3b`
  output is rough (it invented a `pw_x` flag, omitted atomic cards). For quality, switch
  `llm.backend: anthropic` (set ANTHROPIC_API_KEY) or pull `qwen2.5-coder`.
- Tuned for CPU: top_k=3, compact synthesis, request_timeout=600, num_ctx=4096.

Next: implement Phase 2 parsers; optionally create the GitHub repo (pending user OK).
