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

<p align="center"><a href="#about-me">About</a> · <a href="#tech-stack">Tech Stack</a> · <a href="#featured-projects">Projects</a> · <a href="#more-projects--learning-practice">More</a> · <a href="#engineering-method">Method</a> · <a href="#research-directions">Research</a> · <a href="#open-source--collaboration">Open Source</a> · <a href="#github-activity">Activity</a> · <a href="#contact--links">Contact</a></p>

## About me

I am an **undergraduate student at Nanjing Agricultural University (class of 2025)**, majoring in **Agronomy** with a minor in **Computer Science and Technology**.

My learning path starts from real cross-disciplinary problems: document handling in coursework and research, exam revision, agricultural robot perception, and quantitative research workflows have each become runnable, verifiable, maintainable open-source software. I take an idea from a written specification through architecture, module implementation, testing, packaging and release, and keep the validation record in the documentation so others can inspect and extend it.

Four featured projects form one thread: **CleanText Studio** has grown into a one-core, four-form product ecosystem (Desktop / Web / WeChat mini program "JingWen" / Anna Edition), showing full product and engineering-system building; **PestMotion** has completed hardware–software integration and on-device acceptance, showing algorithm research, computer vision and embedded collaboration; **Alpha Mosaic** shows agent-native architecture and multi-agent research workflows; **RecallForge Skill** has been installed and tested in real hosts such as Doubao Office, showing an understanding of Agent Skills, human–AI interaction and real learning needs. They share one method: build a usable prototype first, and back every release with real experiments and test records.

## Tech stack

Grouped by engineering domain, covering technologies actually used in the featured and other public projects. **Upcoming** marks a candidate that has passed validation and is in release finalization; **research / planned** marks directions under study, validation or planning.

| Domain | Technologies, frameworks & methods | Main applications |
| --- | --- | --- |
| Languages | Python (primary) · C · JavaScript / TypeScript · SQL · Shell / PowerShell · HTML / CSS | software engineering, algorithms, exercise banks, automation |
| Web frontend | React 19 · Vite · TypeScript · Web Workers · LocalStorage · Radix UI · CodeMirror 6 · KaTeX | C·Path, RecallForge AI, CleanText Web and the v3.0 frontend |
| Desktop | PySide6 / Qt · Tauri 2 (v3.0 upcoming) · Rust shell · PyInstaller · Inno Setup | CleanText desktop, RecallForge AI Windows package |
| Mobile & mini programs | WeChat native framework (TypeScript + WXML / WXSS) · Vitest · ESLint / Prettier · dark mode & theme config · Word export · local history | JingWen v2.0.0 (CleanText sub-product) |
| Backend & services | FastAPI · REST API · async tasks · IPC (sidecar protocol) · subprocess management & isolation | RecallForge AI, CleanText v3 engine, Alpha Mosaic workers |
| Data storage & processing | SQLite · Pydantic contracts · JSON / JSONL / NDJSON · NumPy · Pandas | paper ledger, task store, factor & data processing |
| Document processing | Markdown AST · DOCX / OOXML · OMML equations · LaTeX parsing · mammoth / turndown / docx · OCR (RapidOCR / Tesseract) | CleanText conversion engine, RecallForge material parsing |
| Artificial intelligence | LLM API integration (BYOK) · llama.cpp local inference · Qwen3.5 GGUF quantized models · structured output · prompt engineering · secret scanning | CleanText AI writing, RecallForge content generation |
| Agent systems & host ecosystems | MCP (stdio / Streamable HTTP) · Agent Skills · tool calling · multi-agent orchestration · external agent adapters · Anna Executa / JSON-RPC host integration · Doubao Office Skill installation practice · evidence provenance & evaluation | Alpha Mosaic, RecallForge Skill, CleanText Anna Edition, Meridian Alpha |
| Computer vision | OpenCV · YOLO detection ingest · multi-object tracking · global data association & identity management | PestMotion (private research) |
| Math & algorithms | Kalman filtering (Joseph form) · Mahalanobis gating · CV / CA / CTRV-lite · IMM · adaptive model selection · shadow evaluation | motion state estimation & short-horizon prediction research |
| Embedded & edge computing | Kendryte K230 / CanMV · Jetson Orin NX · ARM64 / Ubuntu · UART / USB / TCP / RTSP · CUDA / TensorRT (deployment environment) | edge vision ingest; K230 on-device integration and acceptance completed |
| Robotics & automation | coordinate transforms & spatial mapping (research) · advisory planning · RoboMaster C-board integration (team) · ROS 2 / navigation (planned) | agricultural robot system integration research |
| Quantitative & data research | OpenBB · QuantStats · PyPortfolioOpt · TradingAgents adapter · Danelfin / LEAN (not configured / blocked) · factor research · backtest diagnostics | Alpha Mosaic, Meridian Alpha |
| Testing & quality | pytest · Vitest · Playwright · ruff · mypy / Pyright · regression & coverage gates · pip-audit · SBOM | CI across public projects |
| DevOps & deployment | Git / GitHub Actions · Docker · WSL2 · Linux · GitHub Pages · cross-platform packaging · release engineering | automated releases & static deployment |
| Product & interaction design | four-form product ecosystem & rule sync · UI/UX iteration · 12-language i18n (incl. RTL) · light / dark themes · cross-platform host adaptation | CleanText, RecallForge Skill |

## Featured projects

| # | Project | One-line positioning | Status |
| --- | --- | --- | --- |
| 01 | [CleanText Studio](#01--cleantext-studio) | Local-first intelligent text & document workbench, one core in four forms | Public · four-form ecosystem · v3.0.0 upcoming |
| 02 | [PestMotion](#02--pestmotion--agricultural-robotics-research-system) | Motion-intelligence research system for agricultural robotics | Undergraduate research · hardware integration & on-device acceptance completed · source private |
| 03 | [Alpha Mosaic](#03--alpha-mosaic) | Agent-native quantitative research hub | Public · v0.3.0-rc1 prerelease |
| 04 | [RecallForge Skill](#04--recallforge-skill) | Interactive learning Skill for AI hosts | Public · v3.0.0 released · installed & tested in Doubao Office |

### 01 / CleanText Studio

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-v3-cleanup-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/cleantext-v3-cleanup-light.png">
  <img src="assets/projects/cleantext-v3-cleanup-light.png" alt="CleanText Studio v3.0.0 text-cleanup workbench (Chinese UI): a real field-survey Markdown document with structured preview and rendered equations" width="880">
</picture>

**A local-first intelligent text and document workbench: one core, four forms.** Desktop, Web, the WeChat mini program "JingWen" and Anna Edition share the same cleaning and structure specification, each running on its platform-native runtime: the desktop handles long documents and Word typesetting, the web client works install-free, the mini program covers quick mobile cleanup, and Anna Edition brings the same core into a host ecosystem. The current stable release is **v2.5.5-r1**; the next generation, **v3.0.0, is upcoming** — candidate validation has fully passed and release finalization is in progress.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-ecosystem-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/cleantext-ecosystem-light.svg">
  <img src="assets/projects/cleantext-ecosystem-light.svg" alt="CleanText Studio product ecosystem: desktop, web, WeChat mini program JingWen and Anna Edition share one cleaning and structure specification; a rule-sync script keeps the mini program aligned with the desktop" width="1200">
</picture>

- **Structure-aware conversion**: parses Markdown / HTML / DOCX into a unified document tree, preserving headings, lists, links, code, tables and supported equations; the desktop exports recognized LaTeX / OMML equations as editable Word equations.
- **Deterministic agent-ready Markdown**: recognizes numbered steps, preserves code blocks and paths, calls no model, and produces reproducible output.
- **Local-first processing**: the web client processes single files (≤20 MiB) inside a browser Worker and the mini program processes entirely on-device; cleanup and conversion never upload file content.
- **Optional AI refinement (BYOK)**: configure your own provider and key, select text, inspect the request and confirm before sending; keys live in the system credential store.
- **Product engineering**: 12 interface languages (including RTL Arabic), light / dark / system themes, diagnostics and an export review flow.

#### v3.0.0 upcoming

v3.0.0 is CleanText's next-generation interaction and engine release; the candidate build has passed all core validation:

- **New frontend & desktop shell**: React 19 + Radix UI + CodeMirror 6 + KaTeX with a Tauri 2 (Rust) desktop shell; the Python engine runs as a sidecar process serving health checks, cleanup and conversion over protocol v1.
- **Local model inference**: a pinned llama.cpp runtime with Qwen3.5-2B / 4B Q4_K_M GGUF models in the model catalog, hardware-aware Lite / Standard recommendations; cloud BYOK providers remain available.
- **AI writing & Prompt Studio**: writing task controls, an instruction asset library, scenario templates and workflow views; interaction-key audits completed across 12 language directories.
- **Candidate validation record**: web production build passes; 50 Vitest tests and 15 Chromium E2E cases pass; Python regression coverage 91.47%; the packaged sidecar's health, cleanup and conversion chain passes; the desktop build and the portable Windows candidate package (app + engine + runtime, 920 entries) run verified. Release finalization: MSI / NSIS installers and native-window high-DPI scaling checks are in progress.

The screenshots below come from the running v3.0.0 candidate web workbench (real Chromium captures, Chinese UI):

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-v3-prompt-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/cleantext-v3-prompt-light.png">
  <img src="assets/projects/cleantext-v3-prompt-light.png" alt="CleanText Studio v3.0.0 Prompt Studio: instruction asset library, structured block editing and scenario templates (Chinese UI)" width="880">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-v3-writing-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/cleantext-v3-writing-light.png">
  <img src="assets/projects/cleantext-v3-writing-light.png" alt="CleanText Studio v3.0.0 AI writing workbench: task controls and source / result columns (Chinese UI)" width="880">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-v3-conversion-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/cleantext-v3-conversion-light.png">
  <img src="assets/projects/cleantext-v3-conversion-light.png" alt="CleanText Studio v3.0.0 format conversion: fidelity preset, file queue and equation preview (Chinese UI)" width="880">
</picture>

#### WeChat mini program "JingWen" v2.0.0

**JingWen (净文)** is CleanText Studio's WeChat mini-program sub-product (v2.0.0), bringing the same cleaning specification to mobile: Markdown cleanup, PDF broken-line repair, heading & list structure recognition, table structure protection, punctuation & spacing normalization, equation protection, Word export, long-text editing and local history — all processed on-device with no registration or login. Built with TypeScript and native WXML / WXSS, 7 pages and 4 tabs, dark-mode support; the `sync-cleaning-spec` script syncs desktop cleaning rules into the mini-program adapter and checks consistency, keeping both ends behaving identically.

<p align="center">
  <img src="assets/projects/cleantext-wechat-about.webp" alt="JingWen mini program about page: v2.0.0, positioning, desktop recommendation and open-source maintainer" width="300">
  <img src="assets/projects/cleantext-wechat-features.webp" alt="JingWen mini program feature list and privacy note: ten features, fully local processing, registration number" width="300">
</p>

<p align="center">
  <img src="assets/projects/cleantext-wechat-code.webp" alt="Official JingWen WeChat mini-program code (original image, scannable)" width="220">
</p>

<p align="center"><strong>Scan with WeChat to try JingWen</strong> · quick mobile cleanup; complex long documents are best on desktop</p>

#### Anna Edition (Submitted for Review)

Anna Edition brings the CleanText core into the Anna host ecosystem: Executa runtime and JSON-RPC bridge, sampling, APS Files DOCX import/export (hash-verified), Schema 4 SPA wiring, and stricter validation around the host contract. Its current status is **Submitted for Review**, awaiting the host app-store review outcome; it is the fourth product form of the CleanText core within a host ecosystem.

#### Architecture: deterministic engine + optional AI layer

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/cleantext-architecture-light.svg">
  <img src="assets/projects/cleantext-architecture-light.svg" alt="CleanText Studio architecture: a deterministic document engine complemented by an optional AI layer, with desktop and web clients" width="1200">
</picture>

**Why classical algorithms and LLMs coexist**: the deterministic engine handles structure parsing, exact conversion and reproducible output — tasks where every symbol must be explainable and regression-testable; LLMs handle semantic understanding, writing, rewriting and instruction generation — tasks with no single correct answer. The two are architecturally complementary: AI suggestions enter the document tree after user review, while the structure engine always owns the final output.

**My contribution**: solo project. I own product definition, architecture, implementation guidance, testing and release maintenance; AI coding agents assist implementation while requirements, architectural decisions, code review and acceptance stay mine (see [Engineering method](#engineering-method)).

`Python 3.12` · `PySide6 / Qt` · `Tauri 2 / React 19` · `TypeScript / Vite / Web Workers` · `WeChat native` · `Markdown AST / OOXML / OMML` · `pytest / Vitest / Playwright`

[Source repository](https://github.com/SiriZhao/CleanText-Studio) · [Online web workbench](https://sirizhao.github.io/CleanText-Studio/) · [Stable v2.5.5-r1](https://github.com/SiriZhao/CleanText-Studio/releases/latest) · [User guide](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/USER_GUIDE.md) · [Architecture docs](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/ARCHITECTURE.md) · [MIT License](https://github.com/SiriZhao/CleanText-Studio/blob/main/LICENSE)

### 02 / PestMotion — Agricultural Robotics Research System

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile/pestmotion-architecture-light.svg">
  <img src="assets/profile/pestmotion-architecture-light.svg" alt="PestMotion research system overview: vision & edge perception, motion intelligence and robotics integration; solid lines are implemented and hardware-validated, dashed lines are research or team boundaries" width="1200">
</picture>

**Undergraduate research project · hardware–software integration and on-device acceptance completed · source kept private.** PestMotion is a motion-intelligence research system for smart agricultural robotics (SRT). It converts external detection streams and K230 UART v1.1 reports into provenance-carrying typed `DetectionFrame`s, then chains multi-object tracking, image-coordinate motion state estimation, short-horizon motion prediction, replay diagnostics and advisory planning. It covers the full research-engineering chain "perception → estimation → prediction → planning interface → robot collaboration", validated on real hardware.

**Research & engineering practice**: I own machine-vision data ingest and contracts, detection normalization, tracking and prediction algorithms, the visualization and experiment system, the advisory planning path, and the K230-to-workbench integration acceptance; YOLO model training and datasets, mechanics, hardware circuits and chassis control are collaborative team work.

**Motion Intelligence — algorithm engineering**

- Multi-object identity management: Kalman filtering (Joseph-form covariance update), Mahalanobis distance gating, global data association.
- Multi-model motion prediction: CV / CA / acceleration-compensated / CTRV-lite / IMM; adaptive and field-adaptive model selection, shadow evaluation and baseline comparison.
- Why state estimation: detection boxes jitter frame to frame and can disappear, so raw differencing yields unusable "velocity"; filtered estimates keep a consistent motion state under observation noise and missed frames. Why multiple models: crawling, pausing and turning correspond to different motion modes, and a single model biases systematically at mode switches — model selection and shadow evaluation keep immature candidates on a bypass.
- Algorithm output becomes structured data (trajectories, diagnostics, planning advice) for other systems; versioned JSONL replay, fault injection and three-lane separated benchmarks (decoder / full pipeline / replay I/O) localize problems.

**Vision — computer vision & edge perception**

YOLO detection ingest and normalization, OpenCV image processing, K230 / CanMV vision-side UART v1.1 ingest, USB and LAN/RTSP/TCP workflows. On-device acceptance was completed on a CanMV K230 (01Studio-1G, firmware v1.8-0): 100 JPEG frames captured over the serial link, 21 real device frames processed by the IP102 detector on the edge CPU, and a continuous 30-minute stability run with automatic recovery; the deployment platform is NVIDIA Jetson Orin NX 16GB (ARM64 / Ubuntu), with CUDA and TensorRT used as the deployment environment and inference runtime.

**Robotics — system integration research (research / planned)**

Image-to-robot spatial mapping, ROS 2 data interfaces, RoboMaster C-board integration, chassis and autonomous inspection, and future spatial perception and navigation are the next research and planning stage, shown dashed in the diagram; mechanics and electronics are team responsibilities.

**System implementation & experimental validation**

- Real experiment record: full-pipeline replay of a 1735-frame field video, 1106 detections and 2778 valid forecasts, 10.16 fps throughput and 45.3 ms mean inference, experiment state COMPLETE, with overlay video and trajectory CSV fully exported.
- `STABLE_CV` (classical tracker + CV prediction) is the safe default; Robust / IMM / Adaptive configurations remain explicit research or shadow selections.
- Host-side Windows software and the K230 device link has been integrated, while v1.0.5 hardware acceptance remains pending; the system focuses on perception, estimation and prediction, while actuator control belongs to the robot platform.
- Potential IP is respected: public content is limited to authorized parts, while private source, internal parameters and experiment data stay in the research workspace.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-studio-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile/pestmotion-studio-light.png">
  <img src="assets/profile/pestmotion-studio-light.png" alt="PestMotion Studio real experiment replay: frame 480 with four tracked targets, the target-analysis prediction table and runtime throughput / latency measurements" width="880">
</picture>

<sub>PestMotion Studio real experiment replay (captured at 1920×1080): four tracked targets in one frame, image-coordinate motion states, the multi-model prediction table and runtime measurements. The public replay uses a generic COCO detector (its class list contains no pests, so panel class names are generic categories); pest-specific weights stay in the research workspace. The demo disables the detailed-label layer and keeps Track IDs only.</sub>

<img src="assets/profile/pestmotion-workbench.gif" alt="PestMotion Studio workbench motion demo: tracked targets grow from one to four during replay while the prediction table and runtime measurements refresh live" width="880">

<sub>12-second workbench motion demo (real replay recording): tracked targets grow with the scene while the target-analysis panel and runtime measurements refresh frame by frame. [Download the MP4 version](assets/profile/pestmotion-workbench.mp4).</sub>

`Python` · `OpenCV` · `Kalman / IMM` · `UART / USB / TCP / RTSP` · `K230 / Jetson Orin NX` · `replay & experiment evaluation`

`Undergraduate research` · `source private` · `hardware integration & on-device acceptance completed`

### 03 / Alpha Mosaic

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/alpha-architecture-light.svg">
  <img src="assets/projects/alpha-architecture-light.svg" alt="Alpha Mosaic agent-native architecture: hosts and Skills reach one ApplicationService through MCP; an external agent foundation supervises adapters, NDJSON events and a task store; research engines produce evidence-backed reports" width="1200">
</picture>

**Agent-native Quantitative Research Hub.** It organizes excellent open-source data and quant research frameworks into one unified research architecture: evidence collection and provenance, deterministic factors, multi-agent collaboration, external agent integration, reproducible research flows and auditable reports. Currently **v0.3.0-rc1 prerelease** (2026-12-03). It is research infrastructure focused on evidence and reproducibility, with no broker interface and no order route.

- **Single orchestration boundary**: `ApplicationService` is the only orchestration authority; domain contracts never import CLI / MCP / provider internals; Pydantic contracts carry source, timestamp, currency, data quality and PIT guards.
- **External Agent Foundation**: adapter contracts and registry (version-bound discovery), worker supervisor (fixed commands, `shell=False`, distribution allowlist, output and time limits, redaction, process-group termination), NDJSON v1 event parsing (sequence, tool evidence, provenance, missing references), SQLite task store (idempotency keys, restart `INTERRUPTED` fencing, no auto-retry of terminal states).
- **Agent interfaces**: local MCP stdio plus authenticated Streamable HTTP (Bearer, rate limits, localhost by default, audit logs) exposing 37 tools (read-only research surface; external submit/cancel explicitly label quota and cost impact); 5 Agent Skills (including `multi-agent-research`) and a portable plugin package.
- **Research engine ecosystem**: a unified research layer built on mature open-source frameworks — OpenBB / Nasdaq (isolated worker, verified), QuantStats and PyPortfolioOpt (optional adapters, cases computed), TradingAgents v1.0.1 CLI adapter (implemented, WSL2 execution environment to be connected), Danelfin MCP (not configured), QuantConnect LEAN (environment to be configured).

**Key engineering decision**: probabilistic LLM reasoning and deterministic quantitative computation need an explicit boundary. Models may summarize evidence, flag risks and compare scenarios, but financial numbers must come from a source or stay null; missing, conflicting or stale data fails closed explicitly — no prose-filled gaps, no backfilling current scores into history, no invented prices.

**Engineering results**: 502 pytest tests pass; Ruff and Pyright clean; wheel / sdist built with recorded SHA-256; three reproducible research cases (NVDA comprehensive study `PARTIAL`, SPY/QQQM/NVDA risk study `COMPUTED`, constrained minimum-volatility portfolio `COMPUTED`), with inputs keeping `REAL_RECONSTRUCTED` labels and source hashes.

`Python 3.12` · `Pydantic` · `MCP` · `NDJSON / SQLite` · `OpenBB / QuantStats / PyPortfolioOpt` · `multi-agent orchestration`

[Source repository](https://github.com/SiriZhao/alpha-mosaic) · [v0.3.0-rc1 Release](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.3.0-rc1) · [Architecture docs](https://github.com/SiriZhao/alpha-mosaic/blob/main/ARCHITECTURE.md) · [Current state](https://github.com/SiriZhao/alpha-mosaic/blob/main/CURRENT_STATE.md) · [Integration ecosystem](https://github.com/SiriZhao/alpha-mosaic/blob/main/INTEGRATIONS.md) · [Delivery report](https://github.com/SiriZhao/alpha-mosaic/blob/release/v0.3.0/reports/ALPHA_MOSAIC_V0.3.0_DELIVERY.md) · [Apache-2.0](https://github.com/SiriZhao/alpha-mosaic/blob/main/LICENSE)

### 04 / RecallForge Skill

<p align="center">
  <img src="assets/projects/recallforge-banner.svg" alt="RecallForge — turn AI into your interactive learning and revision assistant" width="880">
</p>

**An open-source interactive learning Skill for AI hosts, v3.0.0 released (2026-12-03), installed and tested in Doubao Office.** It grew from the real needs of university coursework and exam revision: turning ordinary AI chat into an interactive workflow with learning state, active recall, testing, feedback and retesting — not a pile of prompts. Given course materials and goals, it first rebuilds a knowledge map, then teaches in small modules, checks understanding with original questions, and schedules retests from the answers you actually submit.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/recallforge-loop-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/recallforge-loop-light.svg">
  <img src="assets/projects/recallforge-loop-light.svg" alt="RecallForge learning loop: materials, knowledge map, module teaching, active recall, original quiz, scored feedback, variant retest, state update" width="1200">
</picture>

- **Learning mechanics**: module-by-module teaching, active recall, original exercises, partial credit per solution step, first-error identification, variant retests, chapter mastery gates (strictly above 85 by default), past papers reserved for explicitly started mock exams, learning-state snapshots and cross-session continuation.
- **Skill engineering**: a directory convention of `SKILL.md` plus `workflows/`, `references/`, `profiles/`, `adapters/`, `agents/`, `templates/`; hosts discover the skill by name and description, then load scoring rules, learning profiles and subject guides on demand; complex learning processes become executable workflows, and progress updates only from answers the learner actually submits.
- **Configurable & extensible**: Default / Sprint / Deep learning profiles, JSON customization (with schema validation), subject adapters and host capability declarations; self-test returns `Status: READY`; dual release forms as Skill ZIP and Plugin ZIP.
- **Cross-platform host adaptation**: host-native interaction controls are preferred for answer submission; where unsupported, the skill falls back to short text replies (e.g. `Q1 B`). It has been installed and run end-to-end in Doubao Office; ChatGPT / Claude provide Skills upload entries, Codex / Claude Code load by file directory, and plain chat prompts remain the universal fallback.

`Agent Skills` · `Markdown / YAML / JSON Schema` · `host capability declarations` · `state protocol & event replay` · `optional Python tooling`

[Source repository](https://github.com/SiriZhao/recallforge-skill) · [Latest Release](https://github.com/SiriZhao/recallforge-skill/releases/latest) · [SKILL.md](https://github.com/SiriZhao/recallforge-skill/blob/main/SKILL.md) · [Engineering architecture](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/architecture.md) · [Compatible hosts](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/compatible-hosts.md) · [MIT License](https://github.com/SiriZhao/recallforge-skill/blob/main/LICENSE)

## More projects & learning practice

**[RecallForge AI](https://github.com/SiriZhao/recallforge-ai)** — a standalone full-stack AI learning and revision workbench (v0.6.0). React 19 + Vite frontend, FastAPI backend; multi-format material parsing with OCR, source evidence and knowledge reconstruction, LLM-driven study-pack generation, active recall and mock exams, Markdown / DOCX / PDF / Anki export, async tasks and a Windows installer. Difference from RecallForge Skill: this is a standalone application, while the Skill is a workflow for AI hosts. [v0.6.0 Release](https://github.com/SiriZhao/recallforge-ai/releases/tag/v0.6.0)

**[Meridian Alpha](https://github.com/SiriZhao/meridian-alpha)** — evidence-driven portfolio decision-support infrastructure. Stateful workflows, deterministic risk controls, a SQLite paper ledger (simulated fills only), structured AI research, CLI / PowerShell / Skill / MCP sharing one application service, and auditable decision records. Current boundary is `PAPER_ONLY`: no broker login, no order submission. Difference from Alpha Mosaic: Meridian targets a "human-authorized decision control plane", Alpha Mosaic an "agent-native research hub"; their runtimes and ledger semantics are independent.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/meridian-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/meridian-light.svg">
  <img src="assets/projects/meridian-light.svg" alt="Meridian Alpha decision stages: data, research, decision and risk gates precede the paper ledger; broker execution disabled" width="720">
</picture>

[Source](https://github.com/SiriZhao/meridian-alpha) · [System boundaries ADR-001](https://github.com/SiriZhao/meridian-alpha/blob/main/docs/adr/ADR-001-system-boundaries.md)

**[C·Path](https://github.com/SiriZhao/c-path)** — a browser-based C learning platform, zero-install and fully online. 48 original exercises and 240 local tests; Sandrun/xcc executes C inside an iframe + Worker sandbox with stdin/stdout/stderr, compile diagnostics, exit codes and timeout limits; browser-local learning state (drafts, progress, export/import); React 19 + strict TypeScript + Vite, Vitest and Playwright automation, GitHub Pages static deployment. [Try it online](https://sirizhao.github.io/c-path/)

## Engineering method

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/ai-engineering-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile/ai-engineering-light.svg">
  <img src="assets/profile/ai-engineering-light.svg" alt="Engineering workflow: problem, specification, architecture, AI-assisted implementation, validation, release, iteration, with human decision and review gates" width="1200">
</picture>

I treat AI coding agents as engineering collaborators and organize development in a specification-driven way. The full path of a typical task:

1. **Problem definition**: start from a real study, research or usage scenario; write down what to solve and what not to solve.
2. **Technical specification**: understand the existing system; write module boundaries, data contracts and acceptance criteria.
3. **Architecture decisions**: technology choices and boundary splits are mine; probabilistic and deterministic components are explicitly separated.
4. **AI-assisted implementation**: Codex, Claude Code, DeepSeek and similar tools assist code understanding, implementation and debugging; complex tasks are split by workspace and module boundary across parallel agents.
5. **Human review & validation**: I review generated code and interpret test results; unit / integration / regression tests, coverage gates and cross-platform builds are mandatory.
6. **Release & maintenance**: CI/CD, versioning, release assets with checksums, changelogs, documentation and experiment records keep the system maintainable.

Requirements, architecture, implementation guidance, validation, debugging, research judgment and maintenance are my actual responsibilities; AI tools amplify execution speed while engineering judgment and acceptance criteria stay human. Every project keeps test records, validation evidence and version boundaries in its documentation so results can be inspected, reproduced and extended.

## Research directions

**Computer science & AI**: Software Engineering · Applied AI · Agentic AI · Multi-Agent Systems · Algorithm Engineering · Computer Vision

**Robotics & hardware–software systems**: Robotics · Edge AI · Embedded Systems · Motion Estimation & Prediction · Intelligent Systems · Hardware–Software Integration · Mechatronics

**Cross-disciplinary applications**: Intelligent Agriculture · Precision Agriculture · Industrial Automation · Intelligent Manufacturing

The agronomy–computing intersection is where my advantage comes from: crop and pest scenarios supply real problems for visual perception, motion estimation and robot systems, and intelligent agriculture is the natural extension of this cross-disciplinary path. I am open to research collaboration, open-source collaboration, software engineering internships, AI and algorithm internships, intelligent robotics and embedded practice, and future cross-disciplinary research opportunities.

## Open source & collaboration

- **Continuously maintained public projects**: CleanText Studio (12-language READMEs and UI, releases and changelogs, security policy, third-party license inventory), Alpha Mosaic, RecallForge Skill / AI, Meridian Alpha and C·Path all ship contribution guides, tests and CI.
- **Attribution & licensing**: own projects use MIT / Apache-2.0; integrated third-party frameworks (OpenBB, TradingAgents, QuantStats, PyPortfolioOpt, Sandrun/xcc and others) keep upstream attribution and licenses, with integration details documented.
- **Contributions welcome**: trying the software, reproducible issue reports, documentation and translation improvements, and host acceptance records are all valuable contributions.

## GitHub activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/generated/snake-light.svg">
  <img src="assets/generated/snake-light.svg" alt="Siri Zhao public GitHub contribution trail" width="880">
</picture>

The [activity workflow](https://github.com/SiriZhao/SiriZhao/actions/workflows/activity.yml) redraws the contribution trail from public data every Monday and Thursday, committing only changed files.

## Contact & links

- [GitHub profile](https://github.com/SiriZhao) · [Public repositories](https://github.com/SiriZhao?tab=repositories)
- [CleanText Studio](https://github.com/SiriZhao/CleanText-Studio) · [Alpha Mosaic](https://github.com/SiriZhao/alpha-mosaic) · [RecallForge Skill](https://github.com/SiriZhao/recallforge-skill) · [C·Path](https://github.com/SiriZhao/c-path)

Feel free to reach out via GitHub Issues or repository discussions about applied AI, research engineering, software systems and internship opportunities. GitHub is the public contact channel I maintain.