# TEK SAYFA RAPOR — 2026-12-11 (Europe/Istanbul)
> Plugin/Skill/MCP optimize prompt → run (B+D) · K-003 · Repo: https://github.com/metinduraktr-44/adops-agents
> Damga: 2026-12-11T11:00:00Z UTC · 13:00+ / 14:00 band local · prev: `docs/RAPOR-TEK-SAYFA-2026-11-27.md`

## 1) Durum
“Bütün eklentileri çalıştır” → **optimize prompt yazıldı + koşturuldu** (family route; live-all yok).
- Prompt: `docs/PLUGIN-MCP-OPERATING-PROMPT.md`
- Araştırma: `RESEARCH/PLUGIN-MCP-OPS-RESEARCH.md`
- Run: `REPORTS/PLUGIN-OPS-RUN-2026-12-11.md`
- Slash: `/eklenti-calistir`
- Registry: **696 / 43 / 81** · ts `2026-12-11T10:59:12Z`
- MCP sample: Canva **ready** · Exa/Vercel **needsAuth**
- Security MODE: **ASSESS-ONLY** (bu tur flip yok)
- Canva: **BRIEF-ONLY**

## 2) Benim yapmam gerekenler (Owner)
| İş | Yön · URL · kısa not |
|---|---|
| **Cursor restart** | New Agent chat · https://cursor.com/docs/agent/chat · `/eklenti-calistir` + skills keşfi |
| **MCP Authorize (Exa)** | Settings→MCP → Exa Authorize · https://cursor.com/docs/context/mcp · sourced delta kapalı |
| **MCP Authorize (Vercel)** | Settings→MCP Vercel · aynı docs · sonra `vercel link` |
| **`vercel link`** | repo kökü · https://vercel.com/docs/cli/project-linking · yoksa `/status` STOP |
| **Canva OAuth (isteğe)** | Canva MCP ready ama `STATE.md` BRIEF-ONLY · ON için OAuth + `CANVA:ON` yaz |
| **`.env.local` rotate** | `docs/LLM-ENV.md` · https://openrouter.ai/settings/keys · commit etme |
| **LATOS CONTEXT brief** | `CONTEXT/CONTEXT_BRIEF.md` → `/latos-baslat` · boşken uydurma kart yok |
| **Security catalog (opsiyonel)** | Semgrep/Snyk `${VAR}` · `.cursor/mcp.json` · Settings→MCP aç |
| **Bu PR review/merge** | açılacak PR URL’si · CI yeşilse merge |

## 3) Onaylayacaklarım
| İş | Not |
|---|---|
| MODE=IMPLEMENT | Hâlâ ASSESS-ONLY — ayrı net “flip et” demeden çevirme (`SECURITY_STATE.md`) |
| Unverified uzman yayın | K-003 human gate |
| CANVA:ON | OAuth sonrası |
| Domain purchase / PDF sign | İsim/form yoksa yok |

## 4) Senin iş listen (Agent)
### Onaylılar
Registry rebuild · research_loop Dec · operating prompt B+D · sourced MCP/skills research · `/eklenti-calistir` · run report

### İleridekiler
Exa auth → ≤5 sourced · Vercel status post-link · Canva brief-only üretim · Security ASSESS deepen · LATOS expand post-CONTEXT

## 5) Roadmap + adam-saat (tahmin)
| P | İş | Saat |
|---|---|---|
| P0 | restart | 0.5 |
| P0 | Exa+Vercel Authorize | 1 |
| P0 | vercel link | 0.5 |
| P0 | env rotate | 0.5 |
| P0 | CONTEXT brief | 2 |
| P0 | PR review | 0.5 |
| P1 | Exa sourced deltas | 8 Agent |
| P1 | Vercel Doctor after link | 1 |
| P1 | LATOS expand | 8 |
| P2 | Security MCP enable | 2 |

Owner P0 ≈ **5.0 saat**.

## 6) 🚩
- live-all-skills · 900M prompt · uydurma top-100 → refuse
- Exa/Vercel needsAuth · Vercel not linked · ASSESS-ONLY · BRIEF-ONLY

## 7) Sourced seed (uzman — tam top-100 değil)
David Soria Parra · Justin Spahr-Summers · Den Delimarsky · Simon Willison · Anthropic Skills docs · MCP spec · Microsoft progressive-tool-loading — URL’ler `RESEARCH/PLUGIN-MCP-OPS-RESEARCH.md`
