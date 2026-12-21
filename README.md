# Dmitry Mayorov

**Machine Learning & Agentic Systems Engineer**

I work on LLM engineering (pretraining data influence, hybrid agent memory, statistical evals), mathematical optimization (M.Sc. in Computer Data Analysis and Assistant Lecturer at FAMCS BSU; B.Sc. Summa Cum Laude `9.05/10`), and formal/systems engineering (`Go`, `Rust`, `Lean 4`, `TLA+`).

Previously ML Engineer Intern on the **YandexGPT Pretrain Quality Team**, where I built an **Influence Functions (EK-FAC)** pipeline with `kronfluence` on multi-GPU PyTorch for `~8B` models, automated distributed runs in Yandex Nirvana, and built a web UI for token-level influence visualization. At **FAMCS BSU**, I teach Optimization Methods and Optimization in Machine Learning, authored a 4-volume illustrated textbook (`643` A4 pages, SymPy-verified), and run a 2-pass OCR/rubric grading system in production (`709` graded student submissions; `452`-submission benchmark: `Exact Match 58.5% -> 80.5%`, `MAE 0.179 -> 0.048`, `3.3%` false penalties).

---

### Selected Repositories

| Project | Focus | Technical Highlights |
| --- | --- | --- |
| **[`darkfactory`](https://github.com/amidrent/darkfactory)** | Verified Multi-Agent SDLC | Go multi-agent spec-to-PR orchestrator (`v3`): **TLA+ / TLC** protocol verification, isolated `bwrap`/Docker test gates, blind cross-model code review, automated rework loop, and a hash-chained append-only audit log (`166k+` events). |
| **[`hilbert-agent`](https://github.com/amidrent/hilbert-agent)** | Sandboxed Telegram AI Agent & Memory | Telegram AI agent (`v0.3.3`) isolated with **Linux Landlock ABI 8** and an ACL matrix (`58/58` probes, `0` leaks), backed by hybrid memory over `178k+` docs (`FTS5 + RRF + MMR`). Dev/Held-Out ablations lifted `R@5` from `82.9%` to `84.3%` and achieved `87.5%` win / `0%` loss (`95.3%` faithfulness) in blind A/B evals. |
| **[`autoresearcher`](https://github.com/amidrent/autoresearcher)** | Formal Math Research Agent | Research AI agent for optimization that proposes conjectures, filters false claims via counterexample search in `Z3` and `SymPy`, and formalizes remaining results in **Lean 4** (`160` machine-checked declarations on `main`, `0 sorry`, standard axioms only). |
| **[`music-restoration`](https://github.com/amidrent/music-restoration)** | Rust / PyO3 Audio DSP Pipeline | Audio restoration pipeline (`v5.1`) with a `Rust`/`PyO3` DSP core (`20–23.6x` speedup with bit-exact PCM SHA-256 parity), `28/30` wins vs SS-PEW (`19.99 dB` median SDR, `10/10` clean controls with `0` false positives), and `600+` regression tests. |
| **[`optimization-books`](https://github.com/amidrent/optimization-books)** | Illustrated Optimization Textbooks | 4-volume A4 textbook series for FAMCS BSU (`v2.0.0`, `643` pages, `50` vector SVGs, `12/12` SymPy-verified, MIT): theory textbook, problem workbook, 46 exam tickets with proofs, and quick guide. Live preview: [`amidrent.github.io/optimization-books`](https://amidrent.github.io/optimization-books/). |

---

### Core Stack

- **LLM & Agents:** Agent Harnesses, RAG / Hybrid Search, Reranking, Agent Memory, Evals
- **ML & Optimization:** PyTorch, HuggingFace, DDP, Z3, SymPy
- **Languages & Infra:** Python, Go, Rust (PyO3), TypeScript, SQL, Bash, Lean 4, TLA+, Docker, Linux, SQLite, GCP

### Contact

- **Location:** Minsk (Office / Hybrid / Remote)
- **Email:** `mydum.bsu@gmail.com`
- **Telegram:** [`t.me/mydum`](https://t.me/mydum)
