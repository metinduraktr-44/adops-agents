# Arşiv 2026-12
> Damga: 2026-12-02T05:08:59Z

- Skills: 132
- Prompts: 122×3
- Web: hibrit org (fonksiyonel + pod) teyit edildi; kaynaklar snapshot.json içinde.
- K-003: 900B karakter / top-100-per-title reddedildi → şablon+≤5 model.

## Refresh cycle
- ts_start/end: 2026-12-02T05:08:59Z
- read_prior: prev=2026-11 ts=2026-11-02T05:07:33Z skills=132
- builder: scripts/build_agency_research_pack.py
- status: GECTI

## Research-loop continue
- ts: 2026-12-02T05:08:59Z
- archive_first: prior=2026-11 {'path': 'data/arsiv/2026-11/snapshot.json', 'ts': '2026-11-02T05:07:33Z', 'skills_count': 132}
- queues: sourced=79 pending=2021 (no invented names)
- skill_agency_registry: rebuilt stamp, no live skill invoke
- Claude Code .docx/.pdf: VM'de yok → PR #628 extract duruyor
- Security MODE: ASSESS-ONLY

## Plugin/MCP agency prompt (2026-12-11)

- ts: 2026-12-11T11:05:00Z
- prior: this file 2026-12-02 + `arsiv/2026-12-arastirma.md`
- Exa: needsAuth 🚩 — WebSearch only
- sourced: MCP authors David Soria Parra + Justin Spahr-Summers (Anthropic 2024-11-25); Agent Skills spec; cursor/plugins; marketplace blog
- pending_query: remaining “top-100” plugin/MCP people **not invented**
- outputs: `docs/PLUGIN-AGENCY-MASTER-PROMPT.md`, `docs/PLUGIN-AGENCY-ROUTING.md`, `data/plugin_agency_adops_fit.json`, `arsiv/2026-12-plugin-mcp-research.md`
- live skill invoke: **0** (K-003)
- Canva BRIEF-ONLY · MODE ASSESS-ONLY · org 600 untouched
