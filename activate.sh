#!/usr/bin/env bash
# Source this to activate the CompCalc Assistant environment.
#   source activate.sh
#
# Everything heavy (conda env, Ollama models, caches) lives on the external HD
# to keep the nearly-full internal disk clear.

ASSIST_ROOT="/Volumes/HD_WORK/assistent_LLM"

if [ ! -d "$ASSIST_ROOT" ]; then
  echo "ERROR: external HD not mounted at $ASSIST_ROOT" >&2
  return 1 2>/dev/null || exit 1
fi

export OLLAMA_MODELS="$ASSIST_ROOT/ollama_models"
export HF_HOME="$ASSIST_ROOT/hf_cache"
export XDG_CACHE_HOME="$ASSIST_ROOT/xdg_cache"
mkdir -p "$OLLAMA_MODELS" "$HF_HOME" "$XDG_CACHE_HOME"

conda activate "$ASSIST_ROOT/env"

echo "CompCalc env active:"
echo "  python        = $(which python)"
echo "  OLLAMA_MODELS = $OLLAMA_MODELS"
echo
echo "Start the model server (in another shell, or backgrounded) with:"
echo "  ollama serve"
