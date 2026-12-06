# Prakhar: facts for the email

Everything here matches the Job CV (`assets/Prakhar_Pandey.pdf`). If a number changes, change it here and in the CV together, so the email and the CV never disagree.

## CVs (the only two allowed)

**Job CV (default)**: `assets/Prakhar_Pandey.pdf`, version made 5 Dec 2026
- sha256: `97e4de77f8976a3d89aad3a339c4f96a76204e828fe250afe7fd2e28673d312b`
- Size: 82,672 bytes
- Says Carrerlift 50,000+ users, 200+ paying. The email numbers come from this CV.

**Research CV**: `assets/Prakhar_Pandey_Research.pdf`, version made 27 Oct 2026
- sha256: `d683f2cfdc4270daa6e8e6c376470270a10423096eef52bf52eef25a25c1c9f5`
- Size: 97,667 bytes
- Leads with the NeurIPS paper, GRPO and RAIVN. Older Carrerlift numbers (30,000+ users), so in research emails don't mention Carrerlift's user count unless this CV gets updated.

Older CVs with the same filenames are in his Gmail (Sep 2026 says 10,000+, Nov 2026 says 50,000+). Never attach those.

To update a CV: replace the PDF in `assets/` with the same name, then update its sha256, size, date and numbers here.

### Which CV to attach

Use the **Research CV** only when one of these is true:
- The company is an AI research lab or does research-first work (frontier labs, applied research groups, academic spinouts)
- The product is evals, benchmarks, agent reliability, safety, or interpretability
- The role title has Research in it (Research Engineer, Research Scientist, Member of Technical Staff at a research lab)
- The recipient is a professor or a PhD researcher

Everything else gets the **Job CV**. If you're unsure, use the Job CV. Say which CV you used, and why, in the report line.

## Links (footer, always all four)

- Portfolio: https://www.prakharpandey.dev
- GitHub: https://github.com/prakhar1605
- LinkedIn: https://www.linkedin.com/in/prakhar-pandey-56267a2a2/
- X: https://x.com/PRAKHARPANDEY31
- Carrerlift (link it in the body when mentioned): https://carrerlift.in

## How he introduces himself

"I'm Prakhar, an AI engineer from IIT Guwahati."

- Never "final-year student" or "currently pursuing". That undersells him.
- Short form for his experience: "multiple AI internships at YC-backed and funded US startups". Use it once at most.
- Open to full-time (internship also fine if that's what they have). Remote from India preferred, with US hours if needed. Open to relocating or onsite when the role needs it (SF, Europe).

## Proof bank

**Carrerlift**: solo-built AI career platform, 50,000+ organic users with zero paid acquisition, 200+ paying users. Matching backend: resume parsing, embeddings, vector search (Supabase pgvector), LLM re-ranking over live jobs. Pipeline refreshes 3,500+ openings every 12 to 24 hours at near-zero infra cost.

**Rowboat Labs (YC S24)**, Agentic AI Engineer intern, May to Aug 2026, remote for SF: built Skills support (agents load instruction packages and tools on demand) in Rowboat, an open-source AI coworker with 15k+ GitHub stars. Shipped ChatGPT OAuth (OAuth 2.0 + PKCE) so users run agents on their existing ChatGPT/Codex subscription. Rebuilt model selection around one shared ModelSelector used on 9 surfaces, with bring-your-own-key. 30+ merged PRs, reviewed by both co-founders.

**RAIVN Lab, University of Washington**, research intern, Jul 2026 to now, remote: multi-agent browser automation where vision-language agents (MolmoWeb, Qwen-VL) drive real browsers from screenshots alone. Parallel orchestration in Python (Playwright, asyncio), manager-worker delegation, best-of-N rollouts judged by an LLM. 2.71x speedup on live runs, 170 tests.

**ThinkSpace AI (Singapore)**, founding team product engineer intern: Electron research assistant with RAG and page-anchored citations over PDFs, Google Drive and live web. Validated by a legal QA team on about 100 gold questions.

**Compeers AI (US)**, AI engineer intern: SEC EDGAR to Google Trends to SWOT pipeline, plus a Reddit audience profiler.

**GRPO post-training**: Qwen2.5-VL-3B, SFT then GRPO on a click reward. ScreenSpot-Web click accuracy from 71.6% to 81.8% (icons 59% to 84%) in about 2 A100-hours.

**Drona AI**: adaptive mock-interview product, 1,000+ organic users. Moved it from Streamlit with a ~500 MB vector stack to serverless Next.js with zero infra cost.

**Research**: sole author, "Navigating Epistemic Parity in LLM Agents", accepted at the NeurIPS 2026 workshop "Who Verifies the Agents?". A 52-scenario benchmark with 1,383 graded runs across 3 models.

**OpenCollab**: open-source MCP server (github.com/prakhar1605/Opencollab-mcp).

Stack: Python, TypeScript, LangGraph/LangChain, MCP, RAG, pgvector, FastAPI, Next.js, Electron, Playwright, PyTorch/TRL.

## Which proof for which company

Pick exactly 2: the best match below, plus Carrerlift's 50,000+ users (unless Carrerlift is the best match, then pick the next one).

| What the company builds | Lead with | Then |
|---|---|---|
| Agent platforms, AI coworkers, devtools, MCP, agent infra | Rowboat Skills + tool loading (15k-star repo) | Carrerlift, OpenCollab |
| Browser / computer-use agents, RPA, web automation | RAIVN multi-agent browser system (2.71x) | GRPO web grounding, Rowboat |
| Search, RAG, knowledge, legal/docs AI | Carrerlift matching (vector search + LLM re-rank) | ThinkSpace RAG with citations |
| Consumer AI, growth-heavy products, hiring/HR tech | Carrerlift 40k users, 200+ paying, zero paid acquisition | Drona AI |
| Evals, reliability, safety, AI research labs | NeurIPS workshop paper (1,383 runs) | RAIVN, Rowboat |
| Model training, fine-tuning, multimodal | GRPO 71.6% to 81.8% | RAIVN VLM agents |
| Fintech, data, market intelligence | Compeers SEC EDGAR pipeline | Carrerlift data pipeline |
| Integrations, auth, platform/backend | Rowboat ChatGPT OAuth (PKCE) + ModelSelector on 9 surfaces | Carrerlift pipeline |
| Forward deployed / solutions engineering | Rowboat (shipped to production with founders) + ThinkSpace (validated with a legal team) | Carrerlift |

## Don't say

- "final-year student", "fresher", "seeking an opportunity"
- Any number not on this page
- The phone number from the CV (it's in the attachment already)
