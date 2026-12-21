# Dmitry Mayorov

**Machine Learning & Agentic Systems Engineer**

I work on LLM engineering (pretraining data influence, hybrid agent memory, statistical evals), mathematical optimization (M.Sc. in Computer Data Analysis and Assistant Lecturer at FAMCS BSU; B.Sc. Summa Cum Laude `9.05/10`), and formal/systems engineering (`Go`, `Rust`, `Lean 4`, `TLA+`).

Previously ML Engineer Intern on the **YandexGPT Pretrain Quality Team**, where I built an **Influence Functions (EK-FAC)** pipeline with `kronfluence` on multi-GPU PyTorch for `~8B` models, automated distributed runs in Yandex Nirvana, and built a web UI for token-level influence visualization. At **FAMCS BSU**, I teach Optimization Methods and Optimization in Machine Learning, authored a 4-volume illustrated textbook (`643` A4 pages, SymPy-verified), and run a 2-pass OCR/rubric grading system in production (`709` graded student submissions; `452`-submission benchmark: `Exact Match 58.5% -> 80.5%`, `MAE 0.179 -> 0.048`, `3.3%` false penalties).

---

### Selected Repositories

| Project | Focus | Technical Highlights |
| --- | --- | --- |
| **[`second-brain`](https://github.com/amidrent/second-brain)** | Bitemporal Agent Memory & Evals | Local bitemporal memory engine (`v5.0.0`, `SQLite WAL + FTS5`, `0` npm deps, `661/661` tests): `as_of`/`known_at` queries, **A-Mem Lite** `retro-link`, SSRF-hardened web capture, crash-safe nightly `sleep` consolidation, **8 read-only MCP tools** (incl. declarative `sb_analyze`: `20/20` SQL parity, `8/8` adversarial rejected), and Dev/Held-Out ablations (`R@5 82.9% -> 84.3%`, `0.0%` private leak, `87.5%` win / `95.3%` faithfulness). |
| **[`hilbert-agent`](https://github.com/amidrent/hilbert-agent)** | Sandboxed Multi-Tenant AI Agent | Self-hosted Telegram research assistant (`v0.3.4`) confined with **`bubblewrap` (`bwrap`) OS sandboxing**, non-root `systemd`, and an `action_principal x delivery_audience` ACL matrix (`58` probes, `65/65` ACL eval assertions, `141/141` security tests, `0` leaks), with per-scope Markdown vaults, isolated guest model, and `Second Brain` MCP integration. |
| **[`darkfactory`](https://github.com/amidrent/darkfactory)** | Verified Multi-Agent SDLC | Go multi-agent spec-to-PR orchestrator (`v3`): **TLA+ / TLC** protocol verification, isolated `bwrap`/Docker test gates, parallel cross-family spec & blind code review, automated rework loop, and a hash-chained append-only audit log (`184k+` events, `26` Go packages). |
| **[`pi-persistent`](https://github.com/amidrent/pi-persistent)** | KV-Cache-Stable Agent Harness | Zero-dependency persistent execution mode for coding agents: append-only `EffortLedger` preserving `97-99%` prompt cache hit across effort switches, verifiable `/goal` loop (`--verify` / `--deliverable`), compaction resilience, and a no-progress circuit breaker. |
| **[`formal-math-papers`](https://github.com/amidrent/formal-math-papers)** · **[`autoresearcher`](https://github.com/amidrent/autoresearcher)** | Formal Math & Verifier-Gated Research | Falsify-first optimization research pipeline (`Z3`/`SymPy`/exact rational oracles -> **Lean 4**, `0 sorry`, standard axioms only) with **4 machine-verified preprints / 19 certified theorems** and interactive proof explorers at [`amidrent.github.io/formal-math-papers`](https://amidrent.github.io/formal-math-papers/). |
| **[`music-restoration`](https://github.com/amidrent/music-restoration)** | Rust / PyO3 + Stem Audio Restoration | Transparency-first audio restoration (`v6`): `Rust`/`PyO3` DSP core (`20-24x` speedup, byte-exact PCM parity), `BS-RoFormer` + `HTDemucs FT` `float64` delta stem restoration, `Apollo` codec rescue (`+4.68 dB` 16-20 kHz), anti-hallucination gates, MCP Audio-QA, blind ABX (`28/30` vs SS-PEW, `19.99 dB` SDR, `0` FP), and `600+` tests. |
| **[`optimization-books`](https://github.com/amidrent/optimization-books)** | Illustrated Optimization Textbooks | 4-volume A4 textbook series for FAMCS BSU (`v2.0.0`, `643` pages, `50` vector SVGs, `12/12` SymPy-verified, MIT): theory textbook, problem workbook, 46 exam tickets with proofs, and quick guide. Live preview: [`amidrent.github.io/optimization-books`](https://amidrent.github.io/optimization-books/). |

---

### Core Stack

- **LLM & Agents:** Agent Harnesses, MCP, RAG / Hybrid Search, Reranking, Agent Memory, Behavioral & Red-Team Evals
- **ML & Optimization:** PyTorch, HuggingFace, DDP, Z3, SymPy
- **Languages & Infra:** Python, Go, Rust (PyO3), TypeScript, SQL, Bash, Lean 4, TLA+, Docker, Linux (`bwrap`, `systemd`), SQLite, GCP

### Contact

- **Location:** Minsk, Belarus (Office / Hybrid / Remote)
- **Email:** `mydum.bsu@gmail.com`
- **Telegram:** [`t.me/mydum`](https://t.me/mydum)
