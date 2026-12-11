# VARIANT — Research loop (archive-first)

> Damga: 2026-12-11T11:05:00Z · Parent: `docs/PLUGIN-AGENCY-MASTER-PROMPT.md`  
> TR: Aylık READ→DELTA→DIFF→WRITE. Uydurma top-100 yok.

## Extra steps (before parent Step D)

1. Read `data/arsiv/<prev-month>/NOTES.md` + `arsiv/<prev-month>-arastirma.md`.
2. Diff vs `data/title_top100_queues.json` (sourced vs pending).
3. Web/Exa: add **sourced** rows only (URL + date). Cap **≤5 new names** per discipline this run.
4. Write `data/arsiv/YYYY-MM/NOTES.md` append (do not delete ancestors).
5. Calendar: `docs/ARASTIRMA-TAKVIMI.md` if it exists — add a row, do not invent 12-month fake completions.
6. 🚩 Filling 100 slots with guessed journalists/engineers = refuse.

## Topic for plugin/MCP runs

Allowed sourced seeds (2026-12-11 fetch):

- MCP spec + GitHub: https://github.com/modelcontextprotocol/modelcontextprotocol  
  Spec revision note: 2026-07-28 schema in-tree.  
  Named authors (official): David Soria Parra, Justin Spahr-Summers — Anthropic news 2024-11-25 https://www.anthropic.com/news/model-context-protocol
- Agent Skills spec: https://agentskills.io/specification
- Cursor plugins repo: https://github.com/cursor/plugins  
  Blog: https://cursor.com/blog/marketplace (2026-02-17)
- Cursor skills paths (third-party digest; verify): https://www.skillsboard.sh/cursor-skills

Slots 6–100: `pending_query`.

## Run delta

Parent Step D still applies. Do **not** run `research_loop.py` paid sprawl if LLM HTTP 400.
