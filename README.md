# Dmitry Mayorov

**Applied ML, GenAI, Agentic Systems & Formal Verification Engineer**

M.Sc. candidate and Assistant Lecturer in Optimal Control Methods at **FAMCS BSU** (B.Sc. Summa Cum Laude, `9.05/10`). Previously ML Engineer Intern on the **YandexGPT Pretrain Quality Team**, where I scaled **KronFluence (EK-FAC)** training data attribution from prototypes to `~8B`-parameter LLMs on multi-GPU PyTorch with sharded out-of-core factor persistence, custom Yandex Nirvana DAGs, and token-level influence visualization; previously Data Scientist Intern at **EPAM Systems** (time-series forecasting pipelines with rolling backtesting).

I build **deterministic verification systems**, **machine-checked proofs (`Lean 4`, `TLA+`)**, **low-latency `Rust/PyO3` and `Go` kernels**, **hybrid retrieval engines**, and **OS-sandboxed agent runtimes** with honest, reproducible evaluations.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/architecture-map-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/architecture-map-light.svg">
    <img alt="Engineering Architecture Map — Four Pillars: Formal Math & Research, Agentic Systems & Security, Rust/PyO3 Systems & DSP, Applied ML & Retrieval" src="./assets/architecture-map-dark.svg" width="100%">
  </picture>
</p>

---

## Flagship Selected Systems

| System | Domain | Verified Engineering Highlights |
| --- | --- | --- |
| **[`pi-persistent`](https://github.com/amidrent/pi-persistent)** · **[`darkfactory`](https://github.com/amidrent/darkfactory)** | Autonomous Coding Harnesses & Verified SDLC | **`pi-persistent` (`v1.3.0`, `npm:pi-persistent`)**: zero-runtime-dep persistent execution mode with verifier-gated `/goal` loops (`--verify`, `--verify-all`, `--deliverable`), automatic effort escalation (`--escalate-persistent`), cross-wave checkpoints, compaction-resilient waves, no-progress circuit breakers, and `25/25` mutation-killed core tests. On **Terminal-Bench 4.1 CPU** (`10` expert tasks × `4` harnesses, Harbor `0.30.0`): **`10/10` (`100%`) resolved**, `97.0%` cache hit (`97.0%–99.5%` consecutive-turn), **`−34.4%` lower cost** and **`2.03×` fewer input tokens** vs Codex CLI (`8/10`) on the same model.<br>**`darkfactory` (`v3`)**: single-binary **Go** multi-agent SDLC kernel (`26` packages, `495` `Test*` functions, `-race` + `-tags=bwrap`), SHA-256 hash-chained SQLite WAL ledger (`184k+` events, `64/64` green `book.Proof` receipts), **TLA+ / TLC** protocol verification (`6` specs, `5` mutant configs), isolated `bwrap`/Docker L1 gates, and dual blind cross-family L2 review. |
| **[`music-restoration`](https://github.com/amidrent/music-restoration)** | Rust / PyO3 DSP v2 & Stem Audio Restoration | Zero-allocation, `rayon`-parallel **Rust/PyO3** audio DSP suite (`mr_dsp`) with a 4-stage bit-exact restoration chain: dual-residual FIR/MAD + multi-segment **Burg AR / Levinson–Durbin LSAR** de-clicker (`109.1×` realtime, `+5.9 dB` SI-SDR), Goertzel pitch-tracking zero-phase **RBJ** harmonic de-hum (`15.7×` RT, `+9.3 dB`), **Ephraim–Malah Log-MMSE** denoiser with Martin Minimum Statistics (`24.9×` RT, `+7.1 dB`), and sparse-frame **POCS** de-clipper (`+10.7 dB`). Delivers **`20.0–23.6×` speedup** over Python with byte-exact PCM SHA-256 parity, **`19.994 dB`** median ΔSDR across `30` hard-clipped cases (**`28/30` wins** vs SS-PEW, `10/10` clean controls bit-exact), opt-in `BS-RoFormer` + `HTDemucs v4 FT` delta stem restoration, `Apollo` codec rescue (`+4.68 dB` at 16–20 kHz), fail-closed MCP Audio-QA, and blind ABX reports. |
| **[`autoresearcher`](https://github.com/amidrent/autoresearcher)** · **[`formal-math-papers`](https://github.com/amidrent/formal-math-papers)** | Automated Research & Formal Verification (`Lean 4` / ARO) | Falsify-first optimization discovery engine bridging Optimal Guaranteed Control and Two-Stage Adaptive Robust Optimization: T1–T7 exact-rational / `SymPy` / `Z3` falsification batteries, deterministic **3-layer A\* Referee Gate** (claim-to-Lean/script ledger, pre-TeX geometric/novelty falsification checklist, fail-closed review verdict), and **`174`** audited **Lean 4** declarations (`22` modules, `0 sorry`, standard axioms `{propext, Classical.choice, Quot.sound}` only). Accompanied by **`4`** machine-verified preprints / **`19`** certified theorems with offline interactive Proof Explorers at [`amidrent.github.io/formal-math-papers`](https://amidrent.github.io/formal-math-papers/). |
| **[`hilbert-agent`](https://github.com/amidrent/hilbert-agent)** | Sandboxed Multi-Tenant Agent Runtime & Security | Self-hosted Telegram research assistant (`v0.3.4`, Node `>= 24`, Tauri v2 + React 19 desktop sandbox) confined with **`bubblewrap` (`bwrap`)** mount/PID/IPC namespace sandboxing, fd-passed secrets (`--args 3` / `3<`, `0600` read-only mounts), non-root `systemd`, and a dual-axis `action_principal × delivery_audience` ACL matrix (**`58`** red-team probes, **`65/65`** ACL eval assertions, **`141/141`** security tests, **`0`** leaks), with per-scope Markdown vaults and read-only `Second Brain` MCP integration. |
| **[`second-brain`](https://github.com/amidrent/second-brain)** · **`MO-Grader`** | Hybrid Retrieval & Applied ML Evaluation | **`second-brain` (`v5.0.0`)**: zero-dependency bitemporal (`as_of` / `known_at`) MCP memory engine (`SQLite WAL + FTS5`, **`661/661`** offline tests, `0` npm deps): BM25 + exact cosine scan (**`109k × 768` in `18.4 ms`** via `SharedArrayBuffer` + 8 worker threads) with RRF fusion (`v4-deep` Recall@5 `82.9% → 84.3%`, `0.0%` secret leakage), SSRF-hardened capture, A-Mem Lite retro-linking, crash-safe sleep consolidation, and **8 read-only MCP tools** including declarative `sb_analyze` (`20/20` SQL parity, `8/8` adversarial rejected).<br>**`MO-Grader` / `MO-Tracker` (BSU FAMCS)**: production grading pipeline across **`709`** confirmed student submissions (`0` portal desyncs); 2-pass blind consensus calibrated on **`452`** real submissions lifting Exact Match **`58.5% → 80.5%`**, cutting MAE **`0.179 → 0.048`** (**`QWK 0.859`**, `3.3%` false-penalty rate, human-in-the-loop draft-only). |
| **[`fpmi-schedule`](https://github.com/amidrent/fpmi-schedule)** | Offline-First Cross-Platform Utility | Serverless BSU FAMCS timetable suite (**Tauri v2**, **React/Vite PWA** with Workbox, and **Android APK** with native home-screen widget & local reminders): live class/break countdowns, multi-group/lecturer shared free-slot finder, free-room lookup, floor/campus maps, `.ics` export, and automated daily CI data sync with fail-closed rollback on parse errors. Live web app: [`amidrent.github.io/fpmi-schedule`](https://amidrent.github.io/fpmi-schedule/). |

---

## Research & Engineering Focus

- **Optimal Control & Adaptive Robust Optimization (ARO):** Exact reformulations between optimal guaranteed control and two-stage/multistage ARO, affine and lifted decision-rule hierarchies, and non-anticipativity bounds. Author of **[`optimization-books`](https://github.com/amidrent/optimization-books)** (`v2.0.0`, 4-volume A4 textbook series for FAMCS BSU, `643` pages, `50` vector SVGs, `12/12` SymPy-verified, MIT · [`live preview`](https://amidrent.github.io/optimization-books/)).
- **Mechanized Proofs & Protocol Verification:** Machine-checked optimization theorems in **Lean 4** (`0 sorry`, `leanchecker`-replayed, standard axioms only) paired with **TLA+ / TLC** distributed state-machine invariants and mutant-catching checks.
- **Deterministic Verification & Anti-Reward-Hacking:** Exact-rational (`Fraction`) + `SymPy` + `Z3 UNSAT` verifiers for RLVR/GRPO optimization tasks (`100.0%` / `276/276` catch rate across `12` reward-hacking vectors at `0.18–0.47 ms` median latency, where a float/sampling proxy was bypassed `88.4%` of the time), fail-closed coding-agent `/goal` loops, and calibrated LLM-as-a-Judge pipelines.
- **Low-Latency Systems & Applied ML:** Scaling **KronFluence / EK-FAC** training data attribution to `~8B` LLMs, zero-allocation `Rust/PyO3` DSP engines, single-binary `Go` orchestration daemons, and `SQLite WAL/FTS5` hybrid retrieval.

---

## Tech Stack

| Layer | Technologies |
| --- | --- |
| **Languages** | Rust (`PyO3`, `rayon`), Go, Python, TypeScript (`Node 22/24`, React 19), SQL, Bash |
| **ML, Optimization & Evals** | PyTorch (`DDP`, `KronFluence` / EK-FAC), `CVXPY`, `SymPy`, `Z3`, `SciPy` / `NumPy`, Hybrid RAG (`FTS5` BM25 + RRF), Behavioral & Red-Team Evals |
| **Formal Verification** | Lean 4 (`Mathlib`, `leanchecker`), TLA+ / TLC |
| **Systems & Runtime** | Linux Sandboxing (`bubblewrap` / `bwrap`, `systemd`), Docker, SQLite (`WAL`, `FTS5`), MCP, Tauri v2, Vite, Tailwind v4, LaTeX |

---

**Contact:** Minsk, Belarus (Office / Hybrid / Remote) · `mydum.bsu@gmail.com` · [`t.me/mydum`](https://t.me/mydum)
