# PLUGIN / MCP / SKILL — routing for this product

> Damga: 2026-12-11T11:05:00Z · Machine: `data/plugin_agency_adops_fit.json`  
> TR: **adops-agents web app değil.** 🚩 900 skill canlı = refuse.

Parent prompt: `docs/PLUGIN-AGENCY-MASTER-PROMPT.md`.  
Lookup: `.cursor/skills/<name>` → `data/plugin_agency_adops_fit.json` families → `data/skill_agency_registry.json` (696 skills / 43 marketplace families / 81 MCP — **route, do not invoke all**).  
CLI: `python3 scripts/plugin_agency_lookup.py <slug>`.

## How to read `adops_fit`

| Value | Meaning |
|---|---|
| `use` | Read skill + maybe **one** MCP after schema discover |
| `docs` | Read SKILL.md / official URL; no live mutate |
| `skip` | Do not call. Log 🚩 if user insists |

Ladder per family (already in registry): **EVP → Director → Lead → Specialist → Analyst**.

## A. In-repo `.cursor/skills` (42) — this is the real agency surface

| Family (mini-ajans) | Skills | Use when | Skip when |
|---|---|---|---|
| **router** · cto-platform | `skill-agency-router`, `domain-obs-router`, `holding-agency-router` | User dumps many `/skills`, MCP names, holding/OpCo | Never skip the **lookup**; skip live children |
| **creative-canva** · cmo-brand | 8× `canva-*` + brief/spec/archive | Owner filled `CONTEXT/CONTEXT_BRIEF.md`; Canva briefs/specs | `CANVA:ON` without OAuth; generate-image/create-design; **do not** send Canva briefs to `design-figma` |
| **security-giga** · cto-platform | 21 defense skills | Gap notes, control mapping, ethics/secret hygiene | MODE flip; exploit/PoC; enable security MCP catalog |
| **latos** · coo-delivery | 6 talent/org engines | Job cards, inventory, phased headings | Claim 600×200 done; invent experts |

`.cursor/mcp.json`: **Canva URL** + security servers **OFF** (`${VAR}` only).

## B. Session MCP namespaces (catalog, not a run list)

This Cloud Agent session exposes many marketplace servers (AWS, Vercel, Convex, Twilio, PostHog, …).  
**Policy:** treat as **library cards**. Discover schema only if `adops_fit=use` and the task needs that vendor.

Always-on for **this** Cloud run:

| Namespace | Use | Skip |
|---|---|---|
| `cursor-cloud` | `batch-fetch-details`, run/env info | Snapshot/pause unless env-setup skill |
| `cursor-github` | read PRs/issues/files | write comments/merge |
| `cursor` (first party) | WebSearch, SetActiveBranch | unrelated GenerateImage spam |
| `Canva` | none until `CANVA:ON` | all design mutations |
| `Exa` | sourced search **if auth** | this run: **needsAuth** → 🚩 |

Everything else in the session catalog → `skip` unless a future product surface exists (see JSON sidecar).

## C. Marketplace families (43) — summary

Full rows: `data/plugin_agency_adops_fit.json` → `marketplace_families`.

**use (1):** `cursor-meta`  
**docs (8):** `research-core`, `web-intel`, `design-figma` (**Figma files only**, not Canva briefs), `product-docs`, `ml-hf`, `obs-elastic`, `ops-pagerduty`, `supply-jfrog`  
**skip (34):** Vercel/Convex/Twilio/DBs/clouds/mobile/QA/APM/… — no runtime here.

## D. Conversation lesson (bc-fee138df… transcript grep)

Owner repeatedly asked: run **all** skills + 900B prompt + top-100 people + merge everything.  
Prior agents correctly 🚩’d that. This routing table is the **durable** alternative so the next turn does not re-litigate.

PR **#638** is LATOS H004–H010 — **separate**. Do not overwrite its body.
