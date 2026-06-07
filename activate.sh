#!/usr/bin/env bash
# Source this to activate the CompCalc Assistant environment.
#   source activate.sh
#
# The project lives on the internal disk; Ollama models use the default
# ~/.ollama/models location, so no path redirection is needed.

ASSIST_ROOT="$HOME/assistent_LLM"

conda activate "$ASSIST_ROOT/env"

echo "CompCalc env active:"
echo "  python = $(which python)"
echo
echo "Start the model server (in another shell, or backgrounded) with:"
echo "  ollama serve"
