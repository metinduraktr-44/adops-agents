#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Stdlib checks for PR #640 Bugbot fixes (lookup + sidecar preserve)."""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    lookup_mod = _load("plugin_agency_lookup", ROOT / "scripts" / "plugin_agency_lookup.py")
    builder = _load("build_skill_agency_registry", ROOT / "scripts" / "build_skill_agency_registry.py")

    # --- lookup order ---
    canva = lookup_mod.lookup("canva-brand-check")
    if canva["source"] != "in-repo" or canva["family"] != "creative-canva":
        fail(f"canva-brand-check expected in-repo/creative-canva got {canva}")
    router = lookup_mod.lookup("skill-agency-router")
    if router["source"] != "in-repo" or router["family"] != "router":
        fail(f"skill-agency-router expected in-repo/router got {router}")
    latos = lookup_mod.lookup("job-card-engine")
    if latos["source"] != "in-repo" or latos["family"] != "latos":
        fail(f"job-card-engine expected in-repo/latos got {latos}")
    sec = lookup_mod.lookup("threat-modeling")
    if sec["source"] != "in-repo" or sec["family"] != "security-giga":
        fail(f"threat-modeling expected in-repo/security-giga got {sec}")
    figma = lookup_mod.lookup("figma-generate-design")
    if figma["source"] != "registry" or figma["family"] != "design-figma":
        fail(f"figma-generate-design expected registry/design-figma got {figma}")
    if figma.get("adops_fit") != "docs":
        fail(f"figma marketplace fit should be docs got {figma}")
    twilio = lookup_mod.lookup("twilio-sms-send-message")
    if twilio["source"] != "registry" or twilio["family"] != "comms-twilio":
        fail(f"twilio expected registry/comms-twilio got {twilio}")
    if twilio.get("adops_fit") != "skip":
        fail(f"twilio marketplace fit should be skip got {twilio}")
    meta = lookup_mod.lookup("babysit")
    if meta["source"] != "registry" or meta["family"] != "cursor-meta":
        fail(f"babysit expected registry/cursor-meta got {meta}")
    if meta.get("adops_fit") != "use":
        fail(f"cursor-meta marketplace fit should be use got {meta}")
    if lookup_mod.marketplace_fit_for_family("no-such-family", fit_preview := {"marketplace_families": []}) != "docs":
        fail("unknown marketplace family must default to docs")
    missing = lookup_mod.lookup("not-a-real-skill-xyz")
    if missing["source"] != "unknown":
        fail(f"unknown skill should be unknown got {missing}")
    if canva.get("adops_fit") != "docs":
        fail(f"listed canva sidecar fit should stay docs got {canva}")
    if router.get("adops_fit") != "use":
        fail(f"listed router sidecar fit should stay use got {router}")

    # Unlisted in-repo skill must not invent family `in-repo` or adops_fit=use
    orig_dir = lookup_mod.SKILLS_DIR
    with tempfile.TemporaryDirectory() as td:
        ghost = Path(td) / "unlisted-pack-skill"
        ghost.mkdir()
        (ghost / "SKILL.md").write_text("# ghost\n", encoding="utf-8")
        lookup_mod.SKILLS_DIR = Path(td)
        try:
            ghost_hit = lookup_mod.lookup("unlisted-pack-skill")
        finally:
            lookup_mod.SKILLS_DIR = orig_dir
        if ghost_hit["source"] != "in-repo":
            fail(f"unlisted pack skill source should be in-repo got {ghost_hit}")
        if ghost_hit.get("family") is not None:
            fail(f"unlisted pack skill must not invent a family got {ghost_hit}")
        if ghost_hit.get("adops_fit") != "docs":
            fail(f"unlisted pack skill adops_fit must be docs not use got {ghost_hit}")

    # --- figma family must not claim Canva briefs ---
    fit = json.loads((ROOT / "data" / "plugin_agency_adops_fit.json").read_text(encoding="utf-8"))
    figma_row = next(r for r in fit["marketplace_families"] if r["id"] == "design-figma")
    when = (figma_row.get("when") or "").lower()
    skip = (figma_row.get("skip") or "").lower()
    if "canva brief" in when or when.startswith("canva"):
        fail(f"design-figma.when still points at Canva briefs: {figma_row['when']}")
    if "creative-canva" not in skip and "canva brief" not in skip:
        fail(f"design-figma.skip should send Canva briefs to creative-canva: {figma_row['skip']}")

    # --- merge preserves sidecar keys even if payload starts empty ---
    with tempfile.TemporaryDirectory() as td:
        fake = Path(td) / "skill_agency_registry.json"
        fake.write_text(
            json.dumps({
                "_meta": {
                    "ts": "old",
                    "adops_fit_sidecar": "data/plugin_agency_adops_fit.json",
                    "adops_fit_ts": "2026-12-11T11:05:00Z",
                    "master_prompt": "docs/PLUGIN-AGENCY-MASTER-PROMPT.md",
                }
            }),
            encoding="utf-8",
        )
        merged = builder.merge_adops_meta({"ts": "new", "skill_count": 1}, fake)
        for key in builder.ADOPS_META_KEYS:
            if not merged.get(key):
                fail(f"merge dropped {key}: {merged}")

        stripped = Path(td) / "stripped.json"
        stripped.write_text(json.dumps({"_meta": {"ts": "x"}}), encoding="utf-8")
        recovered = builder.merge_adops_meta({"ts": "new"}, stripped)
        for key in builder.ADOPS_META_KEYS:
            if not recovered.get(key):
                fail(f"merge did not restore {key} from sidecar file: {recovered}")

    frag = builder.adops_md_fragment()
    if "plugin_agency_adops_fit.json" not in frag or "creative-canva" not in frag:
        fail("AdOps MD fragment missing sidecar / creative-canva")

    in_repo = list(lookup_mod.SKILLS_DIR.glob("*/SKILL.md"))
    if len(in_repo) < 40:
        fail(f"expected ~42 in-repo skills, found {len(in_repo)}")

    print("OK plugin_agency_routing")
    print(f"  in_repo_skills={len(in_repo)}")
    print(f"  canva={canva['family']}/{canva['adops_fit']} latos={latos['family']}")
    print(f"  figma={figma['adops_fit']} twilio={twilio['adops_fit']} babysit={meta['adops_fit']}")
    print(f"  unlisted_pack={ghost_hit['adops_fit']}")
    print(f"  preserved_keys={list(builder.ADOPS_META_KEYS)}")


if __name__ == "__main__":
    main()
