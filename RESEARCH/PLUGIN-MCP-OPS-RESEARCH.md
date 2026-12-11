# RESEARCH — Plugin / Skill / MCP operating model
> Damga: 2026-12-11T10:58:00Z (UTC) · Europe/Istanbul +03 · status: sourced notes (not a top-100 invent)

## Goal
Efficient use of ~696 Cursor skills + ~81 MCP namespaces in this repo **without** live-invoking everything (K-003 + context budget).

## Conversation fit (this thread)
- Owner repeatedly: “BÜTÜN SKİLLER…”, merge, tek sayfa rapor, yapacaklar yön+URL+not.
- Packs already on main: Creative / Security / LATOS GIGA; skill registry v2.9+; Claude Code security ingest.
- Hard laws already enforced: no 900M prompts, no invented top-100, defense-only, `${VAR}` secrets, MODE historically ASSESS-ONLY unless owner unlocks.

## Findings (sourced)

### Progressive disclosure (skills)
| Claim | Source | URL | ts |
|---|---|---|---|
| Load name+description first; SKILL.md on demand; keep SKILL.md lean (~500 lines); split to `references/` | Anthropic Agent Skills best practices | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices | 2026-12-11 |
| `description` is the routing key; `paths` scopes; `disable-model-invocation` for destructive | Ajit Singh / Cursor Skills guide | https://singhajit.com/how-to-create-and-use-skills-in-cursor/ | 2026-06-23 pub / read 2026-12-11 |
| Fully qualify MCP tools as `ServerName:tool_name` | coding-agent-skills best-practices | https://github.com/yu-iskw/coding-agent-skills/blob/main/.cursor/skills/implementing-agent-skills/references/best-practices.md | 2026-12-11 |

### MCP auth & client patterns
| Claim | Source | URL | ts |
|---|---|---|---|
| HTTP MCP ≈ OAuth 2.1 RS; PKCE S256; bearer header; no query tokens; audience binding | MCP Authorization spec | https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization | 2026-12-11 |
| Progressive tool discovery: index → search_tools → load full schemas | MCP Client Best Practices | https://modelcontextprotocol.io/docs/2025-11-25/develop/clients/client-best-practices | 2026-12-11 |
| Skills = workflow expertise; MCP = connectivity | Anthropic article | https://claude.com/resources/articles/extending-claude-capabilities-with-skills-mcp-servers | 2025-12-19 |

### Orchestration patterns
| Claim | Source | URL | ts |
|---|---|---|---|
| Progressive tool loading tiers; entitlement ≠ loading | Microsoft agenticai-design-patterns | https://github.com/microsoft/agenticai-design-patterns/blob/main/assets/orchestration-and-workflows/progressive-tool-loading/README.md | 2026-12-11 |
| LLM/embedding routers with confidence + fallback | mcp-agent Router docs | https://docs.mcp-agent.com/mcp-agent-sdk/effective-patterns/router | 2026-12-11 |

## Sourced people / orgs (seed — NOT a fabricated top-100)
| Name | Role / note | Evidence URL |
|---|---|---|
| David Soria Parra (@dsp / dsp-ant) | MCP co-creator; Lead Maintainer | https://www.anthropic.com/news/model-context-protocol · https://github.com/modelcontextprotocol/modelcontextprotocol |
| Justin Spahr-Summers (@jspahrsummers) | MCP co-creator; Lead Maintainer Emeritus | same + MAINTAINERS.md |
| Den Delimarsky | MCP Lead Maintainer | https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/MAINTAINERS.md |
| Anthropic | Skills + MCP product docs | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices |
| Microsoft (agenticai-design-patterns) | Progressive tool loading pattern | GitHub path above |
| lastmile-ai / mcp-agent | Router pattern docs | https://docs.mcp-agent.com/ |
| Simon Willison | MCP commentary + security notes (Lethal Trifecta / prompt injection) | https://simonwillison.net/tags/model-context-protocol/ · https://simonwillison.net/2024/Nov/25/model-context-protocol/ |

Remaining slots for “top experts per plugin family” → `pending_research` only until Exa/MCP Authorize + human publish gate.

## Repo mapping
| Local artifact | Role |
|---|---|
| `data/skill_agency_registry.json` | 696→43 family router |
| `docs/SKILL-AGENCY-REGISTRY.md` | Human-readable matrix |
| `.cursor/skills/skill-agency-router/SKILL.md` | Runtime skill |
| `.cursor/mcp.json` | Canva + optional security MCP catalog (`${VAR}`) |
| `scripts/build_skill_agency_registry.py` | Rebuild |
| `scripts/research_loop_continue.py` | Archive-first monthly stamp |

## Variants evaluated (prompt design)
| Variant | Idea | Verdict |
|---|---|---|
| A Live-all | Call every skill/MCP | 🚩 refuse — context + auth + K-003 |
| B Family batch | Route to 43 families; run P0 families only | **chosen** |
| C Single mega blob | One 900M prompt | 🚩 refuse |
| D Progressive index | Registry index + on-demand SKILL.md + schema discover before CallDynamicTool | **chosen** (combine with B) |

**Winning combo:** B+D = family mini-agency + progressive disclosure + auth gate.
