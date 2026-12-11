# PLUGIN / MCP / SKILL AGENCY — MASTER PROMPT (runnable)

> Damga: 2026-12-11T11:05:00Z · Europe/Istanbul · Owner: Metin · Repo: `adops-agents`  
> TR: Kullanıcı meta-promptunun **çalışır** hali. Tek çıktıda 900M karakter yok. 900 skill canlı yok.  
> Product: Claude Code / Cursor **component pack + agency OS** — **not a web app**.

Copy this file into an Agent turn as the operator prompt. Do not paste 900B blobs.

---

## 0) Product truth (read first)

| Fact | Path / rule |
|---|---|
| Product | Component pack + 7/24 agency automation (`components/`, `docs/`, `data/`, `scripts/`) |
| Gate | `python3 scripts/validate.py` → `VALIDATION: GECTI` (`npm run validate`) |
| Org | 600 agents **only** via `scripts/generate_org.py` (assert 600) |
| Canva | `STATE.md` → **CANVA:BRIEF-ONLY** until owner OAuth + `CANVA:ON` |
| Security | `SECURITY_STATE.md` → **MODE=ASSESS-ONLY** until owner ticks `TASKS/SEC-T003.md` **and** personally flips MODE |
| Secrets | `${VAR}` / `vault://` / `op://` / `<REDACTED>` only. Never mint keys. Never print values. |
| Defense | No exploit/PoC/phishing/C2. Ethics: `scripts/ethics_check.py` |
| K-003 | No 900M-char prompts. No invented top-100 people. Empty / `pending_query` > fake names. |
| Activation | In-repo (`docs/AKTIVASYON-DURUM.md`). Claude Code paste **cancelled**. |

Owner chat: Turkish, terse. Repo files: English + short TR note.

---

## 1) Hard refuses (print 🚩 + alternative, then continue)

| 🚩 Ask | Why | Alternative |
|---|---|---|
| Run all 900 skills / every MCP live | Wrong product + auth + cost + token death | Route: in-repo skills → `plugin_agency_adops_fit.json` → registry families |
| 900B / 900M character prompt | Physically impossible | This file + generators + progressive `/devam` |
| Invent top-100 experts per title | Fabrication ban | `data/title_top100_queues.json` sourced + `pending_query` |
| `CANVA:ON` without OAuth | User action | Briefs/specs only |
| `MODE=IMPLEMENT` without T003 | Owner gate | Stay ASSESS-ONLY |
| Purchase domain / vercel link / mint API keys | Paid + identity | Owner URLs only |
| Merge PRs / `gh pr merge` | Agent must not merge | Owner merge. New work = **new PR**. If touching #638: `gh pr view 638` first; **preserve human body**. |
| `rm -rf /` or `curl \| bash` | Ethics | Refuse |

---

## 2) Step-by-step (one run)

**Do not skip order.** Stop after step 8 unless owner says `DEVAM`.

### Step A — Read chain (bounded)

1. If given a parent Cloud Agent `bcId`, `cursor-cloud-batch-fetch-details` with `includeTranscripts=true`. **Grep** plugin/MCP/skill/prompt/K-003/merge. Do not dump the full transcript into context.
2. Read: `docs/SKILL-AGENCY-REGISTRY.md`, `data/skill_agency_registry.json` (`_meta` + family ids only), `.cursor/skills/skill-agency-router/SKILL.md`, `.cursor/skills/domain-obs-router/SKILL.md`, `.cursor/rules/skill-agency-routing.mdc`, `CLAUDE.md`, `AGENTS.md`, `STATE.md`, `SECURITY_STATE.md`, `LATOS_STATE.md`.
3. Inventory **this session** MCP namespaces (catalog names only — **do not invoke** each tool) + `.cursor/mcp.json` + `.cursor/skills/*/SKILL.md`.
4. Group by **family mini-agency** EVP → Director → Lead → Specialist → Analyst (titles already in registry `titles[]`).

### Step B — Research (sourced only)

1. Read prior archive first: `data/arsiv/YYYY-MM/NOTES.md` then `arsiv/YYYY-MM-arastirma.md`.
2. Web/Exa **if authenticated**. If Exa `needsAuth` → 🚩 continue with WebSearch + official URLs.
3. Record **≤5 sourced people/orgs per topic** with URL. Remaining slots = `pending_query`. Timestamp under `data/arsiv/YYYY-MM/` and/or `arsiv/YYYY-MM-*.md`. **Never delete** ancestor archives.

### Step C — Improve this prompt (optional)

If the user asked to improve the meta-prompt, write the improved file **before** executing it. Variants (optional): conservative / research-loop / canva-sec-latos.

### Step D — Execute once (outputs, not 900 calls)

Produce **only**:

1. **Routing table** — family + in-repo skill/MCP → when to use → when to skip for this non-web-app. Canonical: `docs/PLUGIN-AGENCY-ROUTING.md` + `data/plugin_agency_adops_fit.json`.
2. **7/24 stamp** — one line in `gundem/` or `IS_LISTESI.md`: daily family route, weekly C-owner, monthly `monthly_research_refresh.py`. Do **not** run `daily_ops.py` unless the owner wants a dirty ops tree.
3. **Job list** — `TASKS/PLUGIN-AGENCY-JOBS.md` (owner vs agent, URLs).
4. **1–3 high-value in-repo artifacts** — registry sidecar / docs / prompt. **Not** 900 skill executions. **Not** org.json resize.

### Step E — Validate, audit, git

1. `python3 scripts/validate.py` must print `VALIDATION: GECTI`. Optional: `ethics_check.py`, `secret_scan.py`.
2. Append `AUDIT_LOG.jsonl` + `BILGI_TABANI.md`.
3. Branch: `cursor/<topic>-00f0` or owner-specified `cursor/plugin-agency-prompt-c8d4` from **`origin/main`**. Do not leave `setup-dev-environment` except to create this branch.
4. Commit logical units. Push. Open a **new** PR to `main`. Do not clobber PR #638 body.

---

## 3) Family operating model (how to “run a skill”)

User names `/some-skill` or dumps 200 slash commands:

1. Resolve family with **this order** (do not skip to the 696-skill registry first):
   1. In-repo `.cursor/skills/<name>/SKILL.md` if present (42 pack skills).
   2. `data/plugin_agency_adops_fit.json` → `in_repo_skill_families` (`router`, `creative-canva`, `security-giga`, `latos`).
   3. `data/skill_agency_registry.json` → `skills[]` → marketplace `family`.
   Helper: `python3 scripts/plugin_agency_lookup.py <slug>`.
2. Load **one** family prompt if present (`data/prompt_bank/`); else this file §0–§2.
3. RACI = family `titles[]` when on the marketplace registry; in-repo packs use pack EVP (`cto-platform` / `cmo-brand` / `coo-delivery`).
4. **Execute** = read matching `.cursor/skills/<name>/SKILL.md` **or** plugin skill **only if** `adops_fit=use` and MCP auth is green.
5. MCP: `GetDynamicTools` schema first. `needsAuth` / `error` → 🚩 docs-only.
6. Stamp audit + bilgi tabanı.

In-repo packs (always prefer over marketplace sprawl):

| Pack | Skills folder / commands | Mode |
|---|---|---|
| Creative | `.cursor/skills/canva-*`, `brief-writer`, `spec-matrix` | BRIEF-ONLY |
| Security | `.cursor/skills/{threat-modeling,layers-engine,…}` `/sec-*` | ASSESS-ONLY |
| LATOS | `title-discovery`, `job-card-engine`, `/latos-*` | phased `/latos-devam` |
| Routers | `skill-agency-router`, `domain-obs-router`, `holding-agency-router` | always |

Marketplace families (`web-vercel`, `comms-twilio`, `db-*`, `cloud-*`, …): **skip live** unless this repo gains a real deployable app **and** owner auth.

---

## 4) MCP policy for this repo

| MCP | Policy |
|---|---|
| Canva | Listed in `.cursor/mcp.json`. Call **only** if `CANVA:ON` + OAuth. Default: no design mutations. |
| Security catalog (semgrep, snyk, sonarqube, trivy, jfrog, endor-labs) | **DEFAULT OFF** in `.cursor/mcp.json`. `${VAR}` only. ASSESS-ONLY. |
| cursor-cloud / cursor-github | Diagnostics + **read** GitHub. `gh` write except `git push` = no. |
| Exa / Bright Data / Apify / Firecrawl | Research when auth green; else WebSearch + archive `pending_query`. |
| Vercel / Convex / Neon / Twilio / etc. | Skip live: this product has no app server/DB/GUI. |

---

## 5) 7/24 loop (stamp, do not invent cron)

| Cadence | Action | Owner |
|---|---|---|
| Daily | `scripts/daily_ops.py` (CI cron) + one family note if plugin work happened | coo-delivery / family analyst |
| Weekly | C-owner: which MCP auth is still 🚩 | cto-platform |
| Monthly | `scripts/monthly_research_refresh.py` + rebuild registry **without** live skill invoke | cso-strategy |
| Per op | ts_start → work → validate → ts_end → `AUDIT_LOG.jsonl` → `BILGI_TABANI.md` | every agent |

---

## 6) Done definition

- Routing table exists and matches “non-web-app”.
- ≤3 artifacts applied; validate GECTI.
- No MODE flip, no Canva live, no fake experts, no 900 live calls.
- Owner one-pager: SENİN İŞ LİSTEN (URL+notes), agent done/next, adam-saat.

Variants: `docs/PLUGIN-AGENCY-MASTER-PROMPT-conservative.md`, `-research-loop.md`, `-canva-sec-latos.md`.
