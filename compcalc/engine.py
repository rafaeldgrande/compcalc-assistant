"""Query engine with code-aware prompting.

CompCalcEngine wraps the vector index and injects a domain-specific system prompt
based on which code (QE / BGW / LAMMPS) the query is about, so generated inputs
follow the right conventions and flag vocabulary.
"""
from __future__ import annotations

from llama_index.core import PromptTemplate

from .codes import detect_code, system_prompt_for
from .config import load_config
from .index import build_index, load_index

BASE_SYSTEM = (
    "You are CompCalc Assistant, an expert in computational materials science. "
    "You help generate and validate inputs for Quantum ESPRESSO, BerkeleyGW, and "
    "LAMMPS. Use the retrieved context — official documentation and the user's own "
    "past inputs — to match their conventions (cutoffs, k-grids, pseudopotentials, "
    "flag style). When you produce an input file, output it verbatim in a fenced "
    "code block, then briefly note the key choices and anything the user must fill "
    "in (file paths, pseudopotential names). If the retrieved context is "
    "insufficient or a flag is uncertain, say so rather than inventing it."
)

_QA_TEMPLATE = (
    "{system}\n\n"
    "Context information (docs and past inputs) is below.\n"
    "---------------------\n"
    "{context_str}\n"
    "---------------------\n"
    "Given the context above and general domain knowledge, answer the query.\n"
    "Query: {query_str}\n"
    "Answer: "
)


class CompCalcEngine:
    def __init__(self, index, cfg: dict):
        self.index = index
        self.cfg = cfg

    @classmethod
    def load(cls, cfg: dict | None = None) -> "CompCalcEngine":
        cfg = cfg or load_config()
        return cls(load_index(cfg), cfg)

    @classmethod
    def build(cls, cfg: dict | None = None) -> "CompCalcEngine":
        cfg = cfg or load_config()
        index, _ = build_index(cfg)
        return cls(index, cfg)

    def query(self, text: str, code: str | None = None):
        code = code or detect_code(text)
        system = BASE_SYSTEM + "\n\n" + system_prompt_for(code)
        template = PromptTemplate(_QA_TEMPLATE.replace("{system}", system))
        retrieval = self.cfg.get("retrieval", {})
        query_engine = self.index.as_query_engine(
            similarity_top_k=retrieval.get("top_k", 6),
            response_mode=retrieval.get("response_mode", "compact"),
            text_qa_template=template,
        )
        return query_engine.query(text)
