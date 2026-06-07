"""Pluggable LLM and embedding backends.

Choose the backend in config.yaml (`llm.backend`):
  - ollama    : local model served by Ollama (default; private, offline, free)
  - anthropic : Claude API (best quality; needs ANTHROPIC_API_KEY + internet)

The rest of the codebase only talks to these factories, so swapping backends
never requires touching the index or engine code.
"""
from __future__ import annotations

import os


def get_llm(cfg: dict):
    backend = cfg["llm"]["backend"]

    if backend == "ollama":
        from llama_index.llms.ollama import Ollama

        oc = cfg["llm"]["ollama"]
        kwargs = dict(
            model=oc["model"],
            base_url=oc.get("base_url", "http://localhost:11434"),
            request_timeout=oc.get("request_timeout", 120),
        )
        if "context_window" in oc:
            kwargs["context_window"] = oc["context_window"]
        if "num_ctx" in oc:
            # actually allocate the context window in Ollama (else it truncates)
            kwargs["additional_kwargs"] = {"num_ctx": oc["num_ctx"]}
        return Ollama(**kwargs)

    if backend == "anthropic":
        from llama_index.llms.anthropic import Anthropic

        ac = cfg["llm"]["anthropic"]
        if not os.environ.get("ANTHROPIC_API_KEY"):
            raise RuntimeError(
                "llm.backend is 'anthropic' but ANTHROPIC_API_KEY is not set. "
                "Export it, or switch llm.backend back to 'ollama'."
            )
        return Anthropic(model=ac["model"])

    raise ValueError(f"Unknown llm.backend {backend!r} (expected 'ollama' or 'anthropic')")


def get_embed_model(cfg: dict):
    ec = cfg["embeddings"]
    backend = ec.get("backend", "ollama")

    if backend == "ollama":
        from llama_index.embeddings.ollama import OllamaEmbedding

        return OllamaEmbedding(
            model_name=ec["model"],
            base_url=ec.get("base_url", "http://localhost:11434"),
        )

    raise ValueError(f"Unknown embeddings.backend {backend!r} (expected 'ollama')")
