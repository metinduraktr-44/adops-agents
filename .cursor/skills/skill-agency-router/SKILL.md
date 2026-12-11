---
name: skill-agency-router
description: Routes Cursor plugin skills and MCPs into AdOps LLM mini-agencies by family. Use when the user names a /skill, asks to run all skills, or requests MCP routing for the agency.
---

# Skill Agency Router

## Instructions

1. Resolve the named skill in this order (do not start at the 696-row registry):
   1. `.cursor/skills/<name>/SKILL.md` if it exists (in-repo pack).
   2. `data/plugin_agency_adops_fit.json` → `in_repo_skill_families` (`router`, `creative-canva`, `security-giga`, `latos`).
   3. `data/skill_agency_registry.json` → `skills[]` → `family`.
   CLI: `python3 scripts/plugin_agency_lookup.py <slug>`.
2. Load matching prompt from `data/prompt_bank/skill_families.json` (`FAM-<family>`) when the hit is a marketplace family; in-repo packs use pack docs.
3. Use family `titles[]` for RACI (EVP→Analyst) on registry families; in-repo packs use pack EVP.
4. Before any MCP call: `GetMcpTools` for the server. If `needsAuth` → 🚩 and continue offline with docs only.
5. Stamp `AUDIT_LOG.jsonl`; append learning to `BILGI_TABANI.md`.
6. Never invent top-100 people or pad prompts (K-003).

## Examples

User: `/firecrawl-scrape competitor landing pages`
→ family `web-intel` → dept `seo` → MCP Bright Data / Apify / Firecrawl → specialist executes → archive.

User: `/twilio-sms-send-message`
→ family `comms-twilio` → needs Twilio auth → if missing 🚩.

## Performance Notes

- Prefer in-repo skill folder + sidecar before the marketplace registry.
- Progressive disclosure: do not load all skill bodies.

## Troubleshooting

- Skill not in registry: check `.cursor/skills/` then sidecar; only then re-run `python3 scripts/build_skill_agency_registry.py` (rebuild **preserves** AdOps sidecar pointers).
- MCP rate limit: fall back to WebSearch / docs MCP; record 🚩.
