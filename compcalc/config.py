"""Configuration loading and path resolution.

Paths in config.yaml are resolved relative to the repo root unless absolute.
A config.local.yaml (gitignored) overrides config.yaml key-by-key, so secrets
and machine-specific paths never touch the tracked file.
"""
from __future__ import annotations

import os
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG = REPO_ROOT / "config.yaml"
LOCAL_CONFIG = REPO_ROOT / "config.local.yaml"


def _deep_update(base: dict, override: dict) -> dict:
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            _deep_update(base[k], v)
        else:
            base[k] = v
    return base


def load_config(path: str | os.PathLike | None = None) -> dict:
    """Load config.yaml, then layer config.local.yaml on top if present."""
    path = Path(path) if path else DEFAULT_CONFIG
    with open(path) as f:
        cfg = yaml.safe_load(f) or {}
    if path == DEFAULT_CONFIG and LOCAL_CONFIG.exists():
        with open(LOCAL_CONFIG) as f:
            _deep_update(cfg, yaml.safe_load(f) or {})
    return cfg


def resolve_path(path: str | os.PathLike) -> Path:
    """Resolve a possibly-relative, possibly ~-prefixed path against the repo root."""
    p = Path(os.path.expanduser(str(path)))
    return p if p.is_absolute() else (REPO_ROOT / p)
