"""Build and load the persistent vector index.

Documents come from data/{docs,inputs,notes} plus any data.extra_dirs (e.g. the
installed Quantum ESPRESSO docs). The index is backed by a persistent Chroma
collection so re-ingestion is incremental and queries don't rebuild from scratch.
"""
from __future__ import annotations

import chromadb
from llama_index.core import (
    Settings,
    SimpleDirectoryReader,
    StorageContext,
    VectorStoreIndex,
)
from llama_index.vector_stores.chroma import ChromaVectorStore

from .config import load_config, resolve_path
from .llm import get_embed_model, get_llm


def _configure_settings(cfg: dict) -> None:
    Settings.llm = get_llm(cfg)
    Settings.embed_model = get_embed_model(cfg)


def _vector_store(cfg: dict) -> ChromaVectorStore:
    persist_dir = resolve_path(cfg["index"]["persist_dir"])
    persist_dir.mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=str(persist_dir))
    collection = client.get_or_create_collection(cfg["index"]["collection"])
    return ChromaVectorStore(chroma_collection=collection)


def _has_ingestible_files(p) -> bool:
    """True if the tree has at least one non-hidden file (SimpleDirectoryReader
    skips hidden files like .gitkeep and errors on an otherwise-empty dir)."""
    return any(
        f.is_file() and not f.name.startswith(".") for f in p.rglob("*")
    )


def _source_dirs(cfg: dict) -> list:
    d = cfg["data"]
    candidates = [d["docs_dir"], d["inputs_dir"], d["notes_dir"]]
    candidates += d.get("extra_dirs") or []
    dirs = []
    for c in candidates:
        p = resolve_path(c)
        if p.exists() and _has_ingestible_files(p):
            dirs.append(p)
    return dirs


def build_index(cfg: dict | None = None):
    """(Re)build the index from all configured source directories."""
    cfg = cfg or load_config()
    _configure_settings(cfg)

    dirs = _source_dirs(cfg)
    if not dirs:
        raise RuntimeError(
            "No non-empty source directories found. Add files under data/ "
            "or point data.extra_dirs at documentation to ingest."
        )

    exclude = cfg["data"].get("exclude") or None
    documents = []
    for d in dirs:
        reader = SimpleDirectoryReader(
            input_dir=str(d), recursive=True, errors="ignore", exclude=exclude
        )
        documents.extend(reader.load_data())

    vector_store = _vector_store(cfg)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)
    index = VectorStoreIndex.from_documents(
        documents, storage_context=storage_context, show_progress=True
    )
    return index, len(documents)


def load_index(cfg: dict | None = None) -> VectorStoreIndex:
    """Load the existing index from the persisted Chroma store."""
    cfg = cfg or load_config()
    _configure_settings(cfg)
    vector_store = _vector_store(cfg)
    return VectorStoreIndex.from_vector_store(vector_store)
