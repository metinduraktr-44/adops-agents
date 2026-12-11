# PLUGIN-AGENCY — job list (2026-12-11)

> TR: Owner vs ajan. URL’ler yönlendirme. 900 live skill yok.

## Agent (this PR) — done when merged

- [x] Master prompt + 3 variants under `docs/PLUGIN-AGENCY-MASTER-PROMPT*.md`
- [x] Routing table + sidecar fit JSON
- [x] Archive stamp (MCP/skills sourced, no fake top-100)
- [ ] Owner merge of **new** PR (not #638)

## Owner (Metin)

- [ ] Cursor restart — https://cursor.com/docs/agent/chat — skills/hooks
- [ ] MCP Authorize only for needed servers — https://cursor.com/docs/context/mcp — Exa was `needsAuth` this run
- [ ] Canva OAuth **if** live design wanted — https://mcp.canva.com — until then BRIEF-ONLY
- [ ] SEC-T003 ticks then **you** flip MODE — `TASKS/SEC-T003.md` — agent will not flip
- [ ] PR #638 merge or close — https://github.com/metinduraktr-44/adops-agents/pull/638 — LATOS headings; dirty vs main
- [ ] Do **not** ask agents to run 900 skills live

## Later (phased)

- [ ] Monthly registry rebuild: `python3 scripts/build_skill_agency_registry.py` — no live invoke; **non-destructive** (merges `adops_fit_sidecar` / `adops_fit_ts` / `master_prompt`; re-appends AdOps MD fragment). Fit rows stay in `data/plugin_agency_adops_fit.json`.
- [ ] Optional: map new Cursor marketplace plugins into sidecar `adops_fit` only
