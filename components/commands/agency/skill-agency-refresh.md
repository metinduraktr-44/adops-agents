---
name: skill-agency-refresh
description: Rebuild skill→agency registry and archive stamp. Use when skills inventory changes or monthly research runs.
---

# /skill-agency-refresh

```bash
python3 scripts/build_skill_agency_registry.py
python3 scripts/validate.py
```

Outputs: `data/skill_agency_registry.json`, `docs/SKILL-AGENCY-REGISTRY.md`, `data/prompt_bank/skill_families.json`, archive snapshot, activation doc append.

Rebuild is **non-destructive** for AdOps pointers (`_meta.adops_fit_sidecar`, `adops_fit_ts`, `master_prompt`). The `use`/`docs`/`skip` table lives only in `data/plugin_agency_adops_fit.json`. Markdown re-appends `docs/fragments/skill-agency-registry-adops.md`.
