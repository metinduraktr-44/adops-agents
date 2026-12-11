#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Resolve a named skill to a family without invoking it.

Lookup order (PR #640 Bugbot):
1. In-repo `.cursor/skills/<name>/SKILL.md`
2. `data/plugin_agency_adops_fit.json` in_repo_skill_families
3. `data/skill_agency_registry.json` skills[]

K-003: route only; do not execute 900 skills.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / ".cursor" / "skills"
FIT_PATH = ROOT / "data" / "plugin_agency_adops_fit.json"
REGISTRY_PATH = ROOT / "data" / "skill_agency_registry.json"


def load_json(path: Path) -> dict:
    if not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def in_repo_skill_path(name: str) -> Path | None:
    skill_md = SKILLS_DIR / name / "SKILL.md"
    return skill_md if skill_md.is_file() else None


def _normalize_fit(value: object) -> str:
    """Missing / unknown fit is docs — never silently `use`."""
    if value in ("use", "docs", "skip"):
        return str(value)
    return "docs"


def family_from_fit(name: str, fit: dict) -> tuple[str, str] | None:
    families = fit.get("in_repo_skill_families") or {}
    for fid, row in families.items():
        skills = row.get("skills") or []
        if name in skills:
            return fid, _normalize_fit(row.get("adops_fit"))
    return None


def marketplace_fit_for_family(family_id: str, fit: dict) -> str:
    """Map a registry family id to sidecar marketplace adops_fit (use/docs/skip)."""
    for row in fit.get("marketplace_families") or []:
        if row.get("id") == family_id:
            return _normalize_fit(row.get("adops_fit"))
    return "docs"


def family_from_registry(name: str, registry: dict) -> str | None:
    for row in registry.get("skills") or []:
        if row.get("skill") == name:
            return str(row.get("family") or "")
    return None


def lookup(name: str) -> dict:
    """Return source + family for a skill slug. Never invent families."""
    slug = name.strip().lstrip("/")
    fit = load_json(FIT_PATH)
    registry = load_json(REGISTRY_PATH)
    local = in_repo_skill_path(slug)
    fit_hit = family_from_fit(slug, fit)

    if local is not None:
        # Unlisted pack skill: docs, not use. Do not invent a family id.
        if fit_hit:
            family, adops_fit = fit_hit
        else:
            family, adops_fit = None, "docs"
        try:
            rel = str(local.relative_to(ROOT))
        except ValueError:
            rel = str(local)
        return {
            "skill": slug,
            "source": "in-repo",
            "family": family,
            "adops_fit": adops_fit,
            "path": rel,
        }
    if fit_hit:
        family, adops_fit = fit_hit
        return {
            "skill": slug,
            "source": "adops_fit",
            "family": family,
            "adops_fit": adops_fit,
            "path": str(FIT_PATH.relative_to(ROOT)),
        }
    fam = family_from_registry(slug, registry)
    if fam:
        return {
            "skill": slug,
            "source": "registry",
            "family": fam,
            "adops_fit": marketplace_fit_for_family(fam, fit),
            "path": str(REGISTRY_PATH.relative_to(ROOT)),
        }
    return {
        "skill": slug,
        "source": "unknown",
        "family": None,
        "adops_fit": None,
        "path": None,
    }


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Resolve skill → family (no live invoke)")
    p.add_argument("skill", help="skill slug or /slash-name")
    args = p.parse_args(argv)
    print(json.dumps(lookup(args.skill), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
