# ARAŞTIRMA — MCP / Cursor skills / plugins · 2026-12-11

> Zaman damgası: 2026-12-11T11:05:00Z · Prior read: `data/arsiv/2026-12/NOTES.md` (2026-12-02) + `arsiv/2026-12-arastirma.md`  
> Kural: sourced URL only · slots boş = `pending_query` · Exa this run: **needsAuth** 🚩 → WebSearch

## Topic: Model Context Protocol

| # | Person / org | Role (sourced) | URL | Note |
|---|---|---|---|---|
| 1 | David Soria Parra | MCP co-creator (Anthropic) | https://www.anthropic.com/news/model-context-protocol | Official launch 2024-11-25 |
| 2 | Justin Spahr-Summers | MCP co-creator | https://github.com/modelcontextprotocol/modelcontextprotocol | README authors; also LinkedIn launch post 2024-11-25 |
| 3 | Anthropic | Protocol steward / news | https://www.anthropic.com/news/model-context-protocol | Org, not a “top-100” filler |
| 4 | MCP spec repo | Spec + schema | https://github.com/modelcontextprotocol/modelcontextprotocol | Spec dir `docs/specification/2026-07-28/` (fetched 2026-12-11) |
| 5 | MCP org | SDKs / servers / registry | https://github.com/modelcontextprotocol | servers, python-sdk, typescript-sdk, inspector, registry |

- Interview (same #1): https://a16z.com/podcast/mcp-co-creator-on-the-next-wave-of-llm-innovation/ (2025-05-02, Yoko Li host)
- Claude explainer: https://claude.com/resources/articles/what-is-model-context-protocol
- 🚩 ARAŞTIRILACAK: slots 6–100 MCP “experts” — **not filled**

## Topic: Agent Skills + Cursor plugins

| # | Source | URL | Note |
|---|---|---|---|
| 1 | Agent Skills specification | https://agentskills.io/specification | `SKILL.md` frontmatter `name`+`description`; folder must match `name` |
| 2 | Cursor plugins (official repo) | https://github.com/cursor/plugins | marketplace.json + per-plugin `.cursor-plugin/plugin.json` |
| 3 | Cursor Marketplace blog | https://cursor.com/blog/marketplace | 2026-02-17 — skills, subagents, MCP, hooks, rules |
| 4 | Skills Board (Cursor skills digest) | https://www.skillsboard.sh/cursor-skills | 2026-08-15 third-party; **verify** against cursor.com/docs/skills |
| 5 | cursor.com/docs/skills | https://cursor.com/docs/skills | cited by groundwork research 2026-07-16; page not re-fetched if blocked |

- Portability note (third-party GitHub): https://github.com/seanwinslow28/groundwork/blob/main/research/2026-07-16-skill-md-portability.md — not an “expert person”
- 🚩 ARAŞTIRILACAK: named Cursor plugin architects beyond official repo/blog — empty rather than invented

## Product implication (adops-agents)

This repo already encodes progressive disclosure (`SKILL.md` short) and MCP `${VAR}` hygiene. Do not copy 900 plugin skills into `components/`. Route via 43 families.
