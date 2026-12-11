## AdOps fit (this product — sidecar, rebuild-safe)

This repo is **not** a web app. Live 900-skill runs are refused.
Rebuild (`scripts/build_skill_agency_registry.py`) **must** re-append this fragment and **must not** drop `_meta` sidecar pointers.

- Operator prompt: `docs/PLUGIN-AGENCY-MASTER-PROMPT.md`
- Routing table: `docs/PLUGIN-AGENCY-ROUTING.md`
- Sidecar (`use`/`docs`/`skip` per family): `data/plugin_agency_adops_fit.json`
- Lookup order: `.cursor/skills/<name>` → sidecar `in_repo_skill_families` → `data/skill_agency_registry.json`
- In-repo skills: **42** under `.cursor/skills/` (router + Canva + Security + LATOS)
- Canva briefs / `CONTEXT_BRIEF` → family **creative-canva**, not `design-figma`
