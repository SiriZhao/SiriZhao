<p align="right"><a href="README.md">简体中文</a> · <strong>English</strong></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/profile/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/profile/hero-light.svg">
    <img src="assets/profile/hero-light.svg" alt="Siri Zhao — undergraduate student, lifelong learner, open-source contributor; software engineering, AI and intelligent systems" width="1200">
  </picture>
</p>

**Siri Zhao** — Undergraduate Student · Lifelong Learner · Open-source Contributor

`Software Engineering` · `AI & Agent Systems` · `Computer Vision` · `Embedded & Edge Computing` · `Intelligent Robotics`

<p align="center"><a href="#about-me">About</a> · <a href="#technical-stack">Stack</a> · <a href="#featured-projects">Featured</a> · <a href="#more-projects--learning-practice">More</a> · <a href="#engineering-method">Method</a> · <a href="#research-interests">Research</a> · <a href="#open-source--collaboration">Open source</a> · <a href="#github-activity">Activity</a> · <a href="#contact--links">Contact</a></p>

## About Me

I am an **undergraduate student at Nanjing Agricultural University (class of 2025)**, majoring in **Agronomy** with a **minor in Computer Science and Technology**.

My path starts from real problems in an interdisciplinary setting: document handling in coursework and research, exam review, perception for an agricultural robot, and quantitative research workflows each became open-source software that runs, can be verified, and can be maintained. I like taking an idea from a written specification through architecture, implementation, testing, packaging and release — and writing the validation record and the boundaries into the docs so someone else can inspect and extend the system.

The four featured projects form one thread: **CleanText Studio** shows complete software product and systems engineering; **PestMotion** shows algorithm research, computer vision and hardware–software integration; **Alpha Mosaic** shows agent-native architecture and multi-agent research workflows; **RecallForge Skill** shows an understanding of Agent Skills, human–AI interaction and real learning needs. They share one method: build a usable prototype, record what was actually tested, and keep uncertainty visible.

## Technical Stack

Grouped by technical domain, covering what the featured and other public projects actually use. Unmarked entries are applied in public projects; **in development** means an unreleased candidate branch; **research / planned** means study, validation or planning — not deployed capability.

| Domain | Technologies, frameworks and methods | Where applied |
| --- | --- | --- |
| Languages | Python (primary) · C · JavaScript / TypeScript · SQL · Shell / PowerShell · HTML / CSS | Software engineering, algorithms, exercise authoring, automation |
| Web frontend | React 19 · Vite · TypeScript · Web Workers · LocalStorage · Radix UI / CodeMirror 6 (in development) | C·Path, RecallForge AI, CleanText Web |
| Desktop | PySide6 / Qt · Tauri 2 (in development) · Rust shell (experimental) · PyInstaller · Inno Setup | CleanText desktop, RecallForge AI Windows package |
| Backend & services | FastAPI · REST APIs · async jobs · IPC (sidecar protocol) · subprocess management and isolation | RecallForge AI, CleanText v3 engine, Alpha Mosaic workers |
| Data & storage | SQLite · Pydantic contracts · JSON / JSONL / NDJSON · NumPy · Pandas | Paper ledger, task store, factors and data processing |
| Document engineering | Markdown AST · DOCX / OOXML · OMML equations · LaTeX parsing · mammoth / turndown / docx · OCR (RapidOCR / Tesseract) | CleanText conversion engine, RecallForge material parsing |
| Artificial intelligence | LLM API integration (BYOK) · llama.cpp local inference (in development) · Qwen3.5 GGUF quantized models (in development) · structured output · prompt engineering · sensitive-data scanning | CleanText AI writing, RecallForge generation |
| Agent systems | MCP (stdio / Streamable HTTP) · Agent Skills · tool calling · multi-agent orchestration · external agent adapters · evidence provenance and evaluation | Alpha Mosaic, RecallForge Skill, Meridian Alpha |
| Computer vision | OpenCV · YOLO detection integration · multi-object tracking · global data association and identity management | PestMotion (private research) |
| Math & algorithms | Kalman filtering (Joseph form) · Mahalanobis gating · CV / CA / CTRV-lite · IMM · adaptive model selection · shadow evaluation | Motion state estimation and short-horizon prediction research |
| Embedded & edge | Kendryte K230 / CanMV · Jetson Orin NX · ARM64 / Ubuntu · UART / USB / TCP / RTSP · CUDA / TensorRT (deployment environment) | Edge vision ingest; on-device acceptance pending |
| Robotics & automation | Coordinate transforms and spatial mapping (research) · observation-only planning advice · RoboMaster C-board integration (team) · ROS 2 / navigation (planned) | Agricultural robot system integration research |
| Quant & data research | OpenBB · QuantStats · PyPortfolioOpt · TradingAgents adapter · Danelfin / LEAN (unconfigured / blocked) · factor research · backtest diagnostics | Alpha Mosaic, Meridian Alpha |
| Testing & quality | pytest · Vitest · Playwright · ruff · mypy / Pyright · regression and coverage gates · pip-audit · SBOM | CI across public projects |
| DevOps & delivery | Git / GitHub Actions · Docker · WSL2 · Linux · GitHub Pages · cross-platform packaging · release engineering | Automated releases and static deployment |
| Product & interaction | UI/UX iteration · 12-language i18n (incl. RTL) · light/dark themes · host-native interaction with graceful fallback | CleanText, RecallForge Skill |

## Featured Projects

| # | Project | One-line positioning | Status |
| --- | --- | --- | --- |
| 01 | [CleanText Studio](#01--cleantext-studio) | Local-first intelligent text and document workbench | Public · v2.5.5-r1 released · v3.0.0 in development |
| 02 | [PestMotion](#02--pestmotion--agricultural-robotics-research) | Motion-intelligence research system for agricultural robotics | Undergraduate research · source currently private |
| 03 | [Alpha Mosaic](#03--alpha-mosaic) | Agent-native quantitative research hub | Public · v0.3.0-rc1 prerelease |
| 04 | [RecallForge Skill](#04--recallforge-skill) | Interactive learning Skill for AI hosts | Public · v3.0.0 released |

### 01 / CleanText Studio

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/cleantext-light.png">
  <img src="assets/projects/cleantext-light.png" alt="CleanText Studio v2.5.5 desktop workspace: source document, structured preview and cleanup rules" width="880">
</picture>

**A local-first intelligent text and document workbench for Windows, macOS, Linux and the Web.** It has grown from a small Markdown-symbol cleaner into a complete document-engineering product: intelligent cleanup, structured Markdown / TXT / DOCX conversion, table and equation handling, preview diagnostics, and optional AI writing with Prompt Studio (v3, in development). The current public release is **v2.5.5-r1**; the next-generation **v3.0.0** is in local development and unpublished.

- **Structure-aware conversion**: Markdown / HTML / DOCX parse into one document tree; headings, lists, links, code, tables and supported formulas survive. Desktop exports recognized LaTeX / OMML equations as editable Word equations.
- **Deterministic Agent-ready Markdown**: recognizes numbered steps, preserves code fences and paths, calls no model, and produces reproducible output.
- **Desktop and Web clients**: desktop adds a file queue, fuller Word handling and optional AI refinement; the Web client processes one file (≤20 MiB) locally inside a browser Worker — cleanup and conversion do not upload file contents.
- **Optional AI refinement (BYOK)**: configure your own provider and key on desktop; select text, inspect the request, confirm before sending. Keys live in the OS credential store.
- **Product engineering**: 12 interface languages (including RTL Arabic), light / dark / system themes, diagnostics and export-review flow.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/cleantext-architecture-light.svg">
  <img src="assets/projects/cleantext-architecture-light.svg" alt="CleanText Studio architecture: a deterministic document engine and an optional AI layer complement each other across desktop and web clients" width="1200">
</picture>

**Why deterministic algorithms and LLMs coexist**: the deterministic engine owns structure parsing, exact conversion and reproducible output — tasks where every symbol must be explainable and regression-testable. The LLM owns semantic understanding, writing, rewriting and instruction generation — tasks with no single correct answer. They are complementary by architecture: AI suggestions enter the document tree only after user review, never as a replacement for the structure engine.

**My contribution**: personal project. I own product definition, architecture, implementation direction, testing and release maintenance; AI coding agents assist implementation, while requirements, architectural decisions, code review and acceptance remain mine (see [Engineering Method](#engineering-method)).

`Python 3.12` · `PySide6 / Qt` · `TypeScript / Vite / Web Workers` · `Markdown AST / OOXML / OMML` · `pytest / Vitest / Playwright`

[Source](https://github.com/SiriZhao/CleanText-Studio) · [Web workspace](https://sirizhao.github.io/CleanText-Studio/) · [Latest release](https://github.com/SiriZhao/CleanText-Studio/releases/latest) · [User guide](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/USER_GUIDE.md) · [Architecture](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/ARCHITECTURE.md) · [MIT License](https://github.com/SiriZhao/CleanText-Studio/blob/main/LICENSE)

<details>
<summary><strong>v3.0.0 development candidate (unreleased)</strong>: new frontend, local models, real candidate screenshots</summary>

v3.0.0 is advancing on local development branches — **unreleased and not pushed to the public repository**. Completed candidate work includes:

- **New frontend and desktop shell**: React 19 + Radix UI + CodeMirror 6 + KaTeX, with a Tauri 2 (Rust) desktop shell; the Python engine runs as a sidecar process serving health, cleanup and conversion over protocol v1.
- **Local model inference**: a pinned llama.cpp runtime; the model catalog offers Qwen3.5-2B / 4B Q4_K_M GGUF quantized models with hardware-aware Lite / Standard recommendations; cloud BYOK providers remain.
- **AI Writing and Prompt Studio**: writing task controls, an instruction asset library, scenario templates and a workflow view; all 12 locale catalogs audited for interaction keys.
- **Candidate validation record**: web production build passes; 50 Vitest tests and 15 Chromium E2E cases pass; Python regression coverage 91.47%; a portable Windows candidate (app + engine + runtime) verified by direct run. **MSI / NSIS installers and native Tauri window inspection are not complete**, and local model inference was not exercised in the browser build.

Screenshots below are captured from the running v3 candidate Web workspace (real Chromium captures, not the native window):

<img src="assets/projects/cleantext-v3-prompt-studio.png" alt="CleanText Studio v3.0.0 development candidate: Prompt Studio asset library and scenario templates (English, light)" width="880">

<img src="assets/projects/cleantext-v3-ai-writing.png" alt="CleanText Studio v3.0.0 development candidate: AI Writing task controls and source/result panes (German, dark)" width="880">

</details>

<details>
<summary>Extension practice: Anna-compatible Edition (unpublished draft)</summary>

An host-compatible adaptation was built on the same CleanText core, adding sampling, APS Files DOCX import/export with hash verification, Schema 4 SPA wiring and Executa JSON-RPC integration, with stricter validation around the host contract. It is an **unpublished draft** frozen at `1.0.0`, with no public repository or release — recorded here as an engineering extension of the CleanText core, not a second public product.

</details>

### 02 / PestMotion — Agricultural Robotics Research

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile/pestmotion-architecture-light.svg">
  <img src="assets/profile/pestmotion-architecture-light.svg" alt="PestMotion research system: vision and edge perception, motion intelligence, and robotics integration lanes; solid lines are verified, dashed lines are research or team boundaries" width="1200">
</picture>

**Undergraduate research project · source code currently private.** PestMotion is a motion-intelligence research system for a smart-agriculture robot (SRT) scenario. It converts external detection streams and K230 UART v1.1 reports into typed, provenance-carrying `DetectionFrame` records, then chains multi-object tracking, image-coordinate motion state estimation, short-horizon prediction, replay diagnostics and observation-only planning advice. It is not a generic tracking tool but a research-engineering record spanning perception → estimation → prediction → planning interface → robot coordination.

**My responsibility boundary**: vision input contracts and ingest, detection normalization, tracking and prediction algorithms, visualization and experiment systems, and the advisory planning path. YOLO model training and datasets, mechanical design, hardware circuits and chassis control are team work and are not presented as my individual results.

**Motion Intelligence — algorithm engineering**

- Multi-object identity management: Kalman filtering with Joseph-form covariance update, Mahalanobis-distance gating, global data association.
- Multi-model motion prediction: CV / CA / acceleration-compensated / CTRV-lite / IMM; adaptive and field-adaptive model selection, shadow evaluation and baseline comparison.
- Why state estimation: detection boxes jitter frame to frame and can drop out, so a raw difference "velocity" is unusable; filtering keeps a consistent motion state under observation noise and missing frames. Why multiple models: crawling, pausing and turning are different motion modes, and a single model is systematically biased at mode switches — model selection and shadow evaluation keep complex candidates in a side lane until they are ready.
- Algorithm output becomes structured data (trajectories, diagnostics, planning advice) that other systems can consume; versioned JSONL replay, fault injection and three separated benchmark tracks (decoder / full pipeline / replay I/O) locate problems.

**Vision — computer vision and edge perception**

YOLO detection integration and normalization, OpenCV image handling, K230 / CanMV UART v1.1 ingest, USB and LAN/RTSP/TCP workflows. Target platforms are NVIDIA Jetson Orin NX 16GB and Kendryte K230 (ARM64 / Ubuntu); CUDA and TensorRT belong to the deployment environment and inference runtime — **they are not a claim of GPU-kernel programming expertise**.

**Robotics — system integration research (research / planned)**

Image-to-robot coordinate mapping, ROS 2 data interfaces, RoboMaster C-board integration, chassis and autonomous patrol, future spatial perception and navigation are all in research or planning stages, drawn with dashed lines; mechanical and electronic parts are team responsibilities.

<img src="assets/profile/pestmotion-studio-live.jpg" alt="Real PestMotion Studio Windows USB/CanMV preview capture: camera frame and runtime diagnostics" width="880">

<sub>Real Windows Studio capture from the local USB/CanMV validation record; evidence of the workbench surface, not a claim of completed Jetson / K230 acceptance.</sub>

**Evidence boundary**: `STABLE_CV` (legacy tracker + CV predictor) is the safe default; Robust / IMM / Adaptive profiles stay explicit research or shadow selections. Host-side Windows software is verified; **real serial hardware, Jetson / K230 on-device and ARM64 runtime acceptance, and long-run field quality remain pending**. The system contains no motor, laser, PWM, CAN or any actuator-control loop. Potential intellectual property is involved, so public content stays within what is already authorized: no private source, internal parameters or experimental data.

`Python` · `OpenCV` · `Kalman / IMM` · `UART / USB / TCP / RTSP` · `K230 / Jetson Orin NX` · `replay and experiment evaluation`

`Undergraduate research` · `Source currently private` · `Hardware acceptance pending`

### 03 / Alpha Mosaic

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/alpha-architecture-light.svg">
  <img src="assets/projects/alpha-architecture-light.svg" alt="Alpha Mosaic agent-native architecture: hosts and Skills reach one ApplicationService through MCP; an external agent foundation supervises adapters, NDJSON events and a durable task store; research engines produce evidence-backed reports" width="1200">
</picture>

**An agent-native quantitative research hub.** It organizes strong open-source data and quant research frameworks into one research architecture: evidence collection and provenance, deterministic factors, multi-agent collaboration, external agent integration, reproducible research workflows and auditable reports. Currently at **v0.3.0-rc1 prerelease** (2026-12-03). It is research infrastructure — **no broker connector, no order route, no claim of demonstrated alpha**.

- **One orchestration boundary**: `ApplicationService` is the single orchestration authority; domain contracts never import CLI / MCP / provider internals; Pydantic contracts carry source, timestamps, currency, data quality and point-in-time guards.
- **External Agent Foundation**: adapter contract and registry (version-bound discovery), worker supervisor (fixed commands, `shell=False`, distribution allowlist, output and time limits, redaction, process-group termination), NDJSON v1 event parsing (sequence, tool evidence, sources, missing citations), and a SQLite task store (idempotency keys, `INTERRUPTED` fencing on restart, no automatic retry of terminal tasks).
- **Agent interface**: local MCP stdio plus authenticated Streamable HTTP (bearer token, rate limits, localhost by default, audit log) with 37 registered tools (read-only research surface; external submission and cancellation explicitly document quota and cost impact); five Agent Skills (including `multi-agent-research`) and a portable plugin package.
- **Research engine ecosystem**: OpenBB / Nasdaq (isolated worker, verified), QuantStats and PyPortfolioOpt (optional adapters, cases computed), a TradingAgents v1.0.1 CLI adapter (**implemented but WSL2 execution is blocked; reports `ADAPTER_PRESENT / UNAVAILABLE` and no authenticated model call occurred**), Danelfin MCP (unconfigured), QuantConnect LEAN (environment blocked). A third-party framework's capability is not my original contribution.

**The key engineering decision**: probabilistic LLM reasoning and deterministic quantitative computation need an explicit boundary. A model may summarize evidence, surface risks and compare scenarios, but financial values must be sourced or remain null; missing, conflicting or stale data fails closed. No prose-filled gaps, no backfilling current scores into history, no invented price levels.

**Verifiable record**: 502 pytest tests pass; Ruff and Pyright report zero errors; wheel / sdist built with recorded SHA-256; three reproducible research cases (NVDA comprehensive research `PARTIAL`, SPY/QQQM/NVDA risk research `COMPUTED`, constrained minimum-volatility portfolio `COMPUTED`), inputs retaining `REAL_RECONSTRUCTED` labels and source hashes. Remote ChatGPT tool invocation remains `NOT_VERIFIED`.

`Python 3.12` · `Pydantic` · `MCP` · `NDJSON / SQLite` · `OpenBB / QuantStats / PyPortfolioOpt` · `multi-agent orchestration`

[Source](https://github.com/SiriZhao/alpha-mosaic) · [v0.3.0-rc1 release](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.3.0-rc1) · [Architecture](https://github.com/SiriZhao/alpha-mosaic/blob/main/ARCHITECTURE.md) · [Current state](https://github.com/SiriZhao/alpha-mosaic/blob/main/CURRENT_STATE.md) · [Integrations](https://github.com/SiriZhao/alpha-mosaic/blob/main/INTEGRATIONS.md) · [Delivery report](https://github.com/SiriZhao/alpha-mosaic/blob/release/v0.3.0/reports/ALPHA_MOSAIC_V0.3.0_DELIVERY.md) · [Apache-2.0](https://github.com/SiriZhao/alpha-mosaic/blob/main/LICENSE)

### 04 / RecallForge Skill

<p align="center">
  <img src="assets/projects/recallforge-banner.svg" alt="RecallForge — turn AI chat into an interactive study and review partner" width="880">
</p>

**An open-source interactive learning Skill for AI hosts, v3.0.0 released (2026-12-03).** It grew from a real undergraduate need — daily coursework and exam review. It organizes ordinary AI chat into a stateful workflow with active recall, testing, feedback and retesting, rather than a pile of prompts. Given course materials and goals, it rebuilds a knowledge map, teaches one small module at a time, checks understanding with original questions, and schedules retests from the answers you actually submit.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/recallforge-loop-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/recallforge-loop-light.svg">
  <img src="assets/projects/recallforge-loop-light.svg" alt="RecallForge learning loop: materials, knowledge map, module teaching, active recall, original quiz, scored feedback, variant retest, state update" width="1200">
</picture>

- **Learning mechanics**: module teaching, active recall, original questions, partial credit by solution step, first-error feedback, variant retests, a chapter mastery gate (strictly above 85 by default), past papers reserved for explicitly started mock exams, learning-state snapshots and cross-session continuation.
- **Skill engineering**: a directory contract of `SKILL.md` plus `workflows/`, `references/`, `profiles/`, `adapters/`, `agents/`, `templates/`; the host discovers the skill by name and description, then loads scoring rules, learning profiles and subject guides on demand. A complex learning process is split into executable workflows, and progress updates only from answers the learner actually submits.
- **Configurable and extensible**: Default / Sprint / Deep profiles, JSON customization with schema validation, subject adapters and host capability declarations; self-test returns `Status: READY`; shipped as both Skill ZIP and Plugin ZIP.
- **Host adaptation and fallback**: host-native controls are preferred for answer return; where unsupported, the flow degrades to short text replies (e.g. `Q1 B`). ChatGPT / Claude Skills upload entries exist, but **native controls and answer return still await real-host acceptance**; Codex / Claude Code load by directory; plain-chat prompts are the universal fallback. No claim that every platform supports full Skill installation.

`Agent Skills` · `Markdown / YAML / JSON Schema` · `host capability declarations` · `state protocol and event replay` · `optional Python toolchain`

[Source](https://github.com/SiriZhao/recallforge-skill) · [Latest release](https://github.com/SiriZhao/recallforge-skill/releases/latest) · [SKILL.md](https://github.com/SiriZhao/recallforge-skill/blob/main/SKILL.md) · [Architecture](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/architecture.md) · [Compatible hosts](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/compatible-hosts.md) · [MIT License](https://github.com/SiriZhao/recallforge-skill/blob/main/LICENSE)

## More Projects & Learning Practice

**[RecallForge AI](https://github.com/SiriZhao/recallforge-ai)** — a standalone full-stack AI study and review workspace (v0.6.0). React 19 + Vite frontend, FastAPI backend; multi-format parsing and OCR, source evidence and knowledge reconstruction, LLM-authored study packs, active recall and mock exams, Markdown / DOCX / PDF / Anki exports, async jobs and a Windows installer. Distinct from RecallForge Skill: this is a standalone application; the Skill is a workflow for AI hosts. [v0.6.0 release](https://github.com/SiriZhao/recallforge-ai/releases/tag/v0.6.0)

**[Meridian Alpha](https://github.com/SiriZhao/meridian-alpha)** — evidence-driven portfolio decision-support infrastructure. Stateful workflows, deterministic risk controls, a SQLite paper ledger (simulated fills only), structured AI research, CLI / PowerShell / Skill / MCP sharing one application service, and auditable decision records. Current boundary is `PAPER_ONLY`: no broker login, no order submission, no live-return claim. Distinct from Alpha Mosaic: Meridian owns the control plane for human-authorized decisions; Alpha Mosaic is an agent-native research hub. Their runtime state and ledger semantics are independent.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/meridian-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/meridian-light.svg">
  <img src="assets/projects/meridian-light.svg" alt="Meridian Alpha decision stages: data, research, decision and risk gates precede the paper ledger; broker execution disabled" width="720">
</picture>

[Source](https://github.com/SiriZhao/meridian-alpha) · [System boundaries ADR-001](https://github.com/SiriZhao/meridian-alpha/blob/main/docs/adr/ADR-001-system-boundaries.md)

**[C·Path](https://github.com/SiriZhao/c-path)** — a browser-first C learning platform, zero install. 48 original exercises with 240 local tests; Sandrun/xcc executes C in an iframe + Worker sandbox with stdin/stdout/stderr, compiler diagnostics, exit codes and timeout limits; browser-local learning state (drafts, progress, export/import); React 19 + strict TypeScript + Vite, Vitest and Playwright automation, GitHub Pages static deployment. [Try it online](https://sirizhao.github.io/c-path/)

**[CS61A-Assignments](https://github.com/SiriZhao/CS61A-Assignments)** — a computer-science fundamentals learning record. Forked from [InsideEmpire/CS61A-Assignments](https://github.com/InsideEmpire/CS61A-Assignments) (UC Berkeley CS61A, 2024 Fall) for personal practice. Course materials belong to the upstream and UC Berkeley; this is not my original project, and it does not imply enrollment at or certification from UC Berkeley.

## Engineering Method

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/ai-engineering-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile/ai-engineering-light.svg">
  <img src="assets/profile/ai-engineering-light.svg" alt="Engineering workflow: problem, specification, architecture, AI-assisted implementation, validation, release, iteration, with human decision and review gates" width="1200">
</picture>

I treat AI coding agents as engineering collaborators, not as a code vending machine. A typical task follows the full path:

1. **Problem definition**: start from a real study, research or usage scenario; write down what is in scope and what is not.
2. **Specification**: understand the existing system; write module boundaries, data contracts and acceptance criteria.
3. **Architecture decisions**: technology choices and boundary splits are mine; probabilistic and deterministic components are explicitly separated.
4. **AI-assisted implementation**: Codex, Claude Code, DeepSeek and similar tools assist code understanding, implementation and debugging; complex tasks are split across workspaces and module boundaries for parallel agents.
5. **Human review and validation**: I review generated code and interpret test results; unit / integration / regression tests, coverage gates and cross-platform builds are mandatory.
6. **Release and maintenance**: CI/CD, versioning, release assets with checksums, changelogs, docs and experiment records keep the system maintainable.

AI-generated code is not described as hand-written, and project contribution is not reduced to AI output: requirements, architecture, implementation direction, validation, debugging, research judgment and maintenance are my actual responsibilities. A passing test proves only the behavior it covers, not production reliability — that boundary is written into every project's docs.

## Research Interests

These are research interests and directions I want to go deeper in — not a claim that all of them are already at professional research level.

**Computer science & AI**: Software Engineering · Applied AI · Agentic AI · Multi-Agent Systems · Algorithm Engineering · Computer Vision

**Robotics & hardware–software systems**: Robotics · Edge AI · Embedded Systems · Motion Estimation & Prediction · Intelligent Systems · Hardware–Software Integration · Mechatronics

**Interdisciplinary applications**: Intelligent Agriculture · Precision Agriculture · Industrial Automation · Intelligent Manufacturing

Agronomy is not a background to escape: crop and pest scenarios supply real problems for visual perception, motion estimation and robot systems, and intelligent agriculture is the natural extension of this interdisciplinary path. I am open to research collaboration, open-source cooperation, software engineering internships, AI / algorithm internships, robotics and embedded practice, and future interdisciplinary research opportunities.

## Open Source & Collaboration

- **Actively maintained public projects**: CleanText Studio (12-language README and UI, releases and changelogs, security policy, third-party license inventory), Alpha Mosaic, RecallForge Skill / AI, Meridian Alpha and C·Path all ship contribution guides, tests and CI.
- **Attribution and licensing**: own projects use MIT / Apache-2.0; third-party frameworks (OpenBB, TradingAgents, QuantStats, PyPortfolioOpt, Sandrun/xcc, …) and course materials (CS61A) keep upstream attribution and license boundaries. Integration is not original authorship, and it grants no data redistribution rights.
- **Contributions welcome**: trying the software, reproducible issue reports, documentation and translation improvements, and host acceptance records are all valuable. There is currently no record of code contributions to third-party upstreams, and this page makes no such claim.

## GitHub Activity

The project notes above carry more signal than a contribution counter. These static assets are regenerated from public data by the in-repo workflow as a quiet record of public repository activity.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/generated/activity-light.svg">
  <img src="assets/generated/activity-light.svg" alt="Static snapshot of Siri Zhao's public GitHub repository activity" width="880">
</picture>

<details>
<summary>Contribution trail (decorative)</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/generated/snake-light.svg">
  <img src="assets/generated/snake-light.svg" alt="Contribution trail through Siri Zhao's public GitHub activity" width="880">
</picture>

</details>

The [activity workflow](https://github.com/SiriZhao/SiriZhao/actions/workflows/activity.yml) redraws these assets every Monday and Thursday and commits only changed files. It does not fabricate contribution, star, language or time statistics, and it creates no meaningless commits to look active.

## Contact & Links

- [GitHub profile](https://github.com/SiriZhao) · [Public repositories](https://github.com/SiriZhao?tab=repositories)
- [CleanText Studio](https://github.com/SiriZhao/CleanText-Studio) · [Alpha Mosaic](https://github.com/SiriZhao/alpha-mosaic) · [RecallForge Skill](https://github.com/SiriZhao/recallforge-skill) · [C·Path](https://github.com/SiriZhao/c-path)

I welcome conversations about applied AI, research engineering, software systems and internships via GitHub issues or repository discussions. GitHub is the public contact route currently maintained here.