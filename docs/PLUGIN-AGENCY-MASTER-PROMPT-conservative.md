# VARIANT — Conservative (docs + in-repo skills only)

> Damga: 2026-12-11T11:05:00Z · Parent: `docs/PLUGIN-AGENCY-MASTER-PROMPT.md`

## Extra constraints

1. **No marketplace MCP writes.** Catalog names only.
2. **No plugin skill bodies** except `.cursor/skills/**` in this repo (42 skills).
3. Canva / Security / LATOS: flags unchanged (BRIEF-ONLY / ASSESS-ONLY / phased).
4. Research: official URLs already in-repo + WebSearch. Skip Exa if `needsAuth`.
5. Artifacts: docs + sidecar JSON. Do not regenerate `org.json`.
6. If user dumps `/skill` list: map via in-repo `.cursor/skills` → sidecar families → registry; execute **zero** marketplace plugin skills.

## When to pick this variant

Default for Cloud Agents on `adops-agents` until owner authorizes a named MCP.

## Run delta vs parent

Skip parent Step B live MCP. Still produce routing table + stamp + ≤3 docs.
