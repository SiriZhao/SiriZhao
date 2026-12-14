<p align="right"><a href="README.md">简体中文</a> · <strong>English</strong></p>

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/hero-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/hero-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/hero-dark.svg">
  <img src="assets/profile/hero-light.svg" alt="Siri Zhao · Nanjing Agricultural University, 2025 cohort · Applied AI, software and robotics" width="100%">
</picture>

<p align="center"><strong>Undergraduate · Lifelong&nbsp;learner · Interdisciplinary&nbsp;explorer · Open‑source&nbsp;contributor</strong></p>

<p align="center"><a href="#featured-projects">Projects</a>&nbsp;·&nbsp;<a href="#02--pestmotion">Research</a>&nbsp;·&nbsp;<a href="#technical-toolkit">Tools</a> <a href="#areas-of-interest">Focus</a>&nbsp;·&nbsp;<a href="#learning-and-engineering">Study</a>&nbsp;·&nbsp;<a href="#connect">Contact</a></p>

## About me

I'm **Siri Zhao**, an undergraduate at **Nanjing Agricultural University** (2025 cohort). I major in **Agronomy** and minor in **Computer Science and Technology**.

How do you keep an equation editable when you export a set of notes to Word? When two AI agents disagree, can you trace each conclusion back to its evidence? By the time a robot processes a camera frame, how far has the subject moved?

These questions shape my open-source projects and undergraduate research. I build **AI applications and multi-agent systems** and study **computer vision, motion prediction and embedded computing** to understand how algorithms behave on real devices.

## Featured projects

01 [**CleanText Studio**](#01--cleantext-studio) · Documents · v3.0.0<br>
02 [**PestMotion**](#02--pestmotion) · Phase I integration complete<br>
03 [**Alpha Mosaic**](#03--alpha-mosaic) · Agent research · v0.3.0-rc1<br>
04 [**RecallForge Skill**](#04--recallforge-skill) · AI tutoring · v3.0.0<br>
05 [**C·Path**](#05--cpath) · 48 C exercises in the browser

### 01 · CleanText Studio

**A local-first workspace for documents and AI writing** · `v3.0.0 stable`

I built CleanText to turn material copied from web pages, PDFs and AI chats into documents I could keep editing. It repairs broken lines, restores headings and lists, and converts between Markdown, plain text and DOCX. A side-by-side preview makes it easy to check equations and tables against the source.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-v3-cleanup-dark.png">
  <img src="assets/projects/cleantext-v3-cleanup-light.png" alt="CleanText Studio v3.0.0 running in a browser with a Markdown field notebook and a rendered leaf area equation" width="100%">
</picture>

The **deterministic document engine** organizes paragraphs, lists, tables and equations into a tree. On desktop, it converts supported LaTeX expressions into native Word equations. **AI writing tools** help with revisions, and the **Prompt Studio** helps writers design, test and reuse instructions. Desktop users can run models locally with llama.cpp or connect a cloud provider.

**One document core, four ways to use it.** Desktop handles long documents, Web runs in a browser, JingWen brings cleanup to WeChat, and Anna Edition integrates document processing into an AI workspace.

[Download for Windows, macOS or Linux](https://github.com/SiriZhao/CleanText-Studio/releases/tag/v3.0.0) · [Open the web app](https://sirizhao.github.io/CleanText-Studio/) · [Source](https://github.com/SiriZhao/CleanText-Studio)

<details>
<summary>Architecture and product design across Desktop, Web, WeChat and Anna</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-ecosystem-dark.svg">
  <img src="assets/projects/cleantext-ecosystem-light.svg" alt="The CleanText family includes Desktop, Web, the JingWen WeChat Mini Program and Anna Edition" width="100%">
</picture>

- **Desktop and Web** share a React 19 interface in 12 languages, including right-to-left Arabic. The Tauri 2 Rust host manages a Python sidecar and exchanges tasks and results over JSON Lines. In the browser, TypeScript Web Workers handle parsing and conversion.
- **Document conversion** maps a Markdown syntax tree to the document model. On DOCX import, supported OMML expressions become equation trees that retain structures such as subscripts and fractions. Desktop also manages Qwen3.5 models in GGUF format and supports cloud AI APIs.
- **JingWen v2.0.0** supports local history and Word export. [WeChat code](assets/projects/cleantext-wechat-code.webp) · [Features](assets/projects/cleantext-wechat-features.webp) · [Version details](assets/projects/cleantext-wechat-about.webp)
- **Anna Edition** uses Executa for file and model access. It imports, restructures and exports DOCX files. The app has been submitted for store review.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-architecture-dark.svg">
  <img src="assets/projects/cleantext-architecture-light.svg" alt="React 19 and Tauri 2 connect to the Python sidecar. The engine handles document structure and connects writing tools to local models and cloud APIs." width="100%">
</picture>

[System architecture](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/ARCHITECTURE.md) · [Markdown adapter](https://github.com/SiriZhao/CleanText-Studio/blob/main/src/cleantext_studio/document/adapters/markdown.py) · [Equation conversion](https://github.com/SiriZhao/CleanText-Studio/blob/main/src/cleantext_studio/math/omml_converter.py)

</details>

### 02 · PestMotion

**Undergraduate research in motion intelligence and robotics** · `Phase I on-device integration complete`

An agricultural robot may see a moving object pause, turn or briefly disappear. Transmission and processing take time, so the latest frame already describes the past. PestMotion (PM) asks **how a robot can use noisy, delayed observations to estimate where an object is now and where it will move next**.

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/pestmotion-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-dark.svg">
  <img src="assets/profile/pestmotion-architecture-light.svg" alt="PestMotion research map. Detection frames, estimated trajectories, planning interfaces and simulated coverage." width="100%">
</picture>

#### Algorithm · Motion intelligence

The tracker converts detections from different sources into timestamped frames and matches objects across frames. A Kalman filter combines each observation with the previous motion estimate to update position and velocity. This keeps the trajectory useful even when the detection box jitters.

Can a predictor that combines motion models anticipate a turn more accurately than a constant-velocity baseline? I replay the same sequence through individual models and an interacting multiple model (IMM) estimator. I compare errors during **straight motion, acceleration and turns**, then measure how those errors change with the prediction horizon.

<details>
<summary>Tracking identities, selecting models and calibrating predictions</summary>

- **Data association.** Mahalanobis distance narrows the set of plausible matches. A global assignment step resolves competing matches across tracks. Track histories make it possible to study missed detections, reappearances and identity switches.
- **Motion models.** I compare constant velocity (CV), constant acceleration (CA) and a simplified turning model (CTRV-lite). The IMM estimator blends these motion hypotheses. An adaptive selector switches predictors as motion changes.
- **Shadow evaluation.** The baseline and alternative models process the same observations in parallel. Once observations for each forecast time arrive, I compare position errors and interval coverage at each horizon.
- **Next experiment.** Vary turn dynamics and communication delay separately to isolate the effects of motion assumptions and stale observations, then calibrate uncertainty by model and horizon.

</details>

#### Vision · Computer vision and edge AI

A **Kendryte K230 running CanMV** captures visual data. The host ingests YOLO detections and processes images with OpenCV. The **NVIDIA Jetson Orin NX** is the platform for my edge computing research. Phase I brought the vision device and host workbench together on hardware. I'm now studying how to measure capture, transport and inference time separately and trace each prediction back to its source frame.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-studio-dark.png">
  <img src="assets/profile/pestmotion-studio-light.png" alt="PestMotion Studio replay at frame 480 with four tracked objects, motion predictions and timing measurements" width="100%">
</picture>

[Watch the 12-second replay (MP4)](assets/profile/pestmotion-workbench.mp4) · In this public replay, the workbench shows four tracks, model predictions and latency measurements alongside results from a general-purpose COCO detector.

<details>
<summary>Edge computing, data transport and performance diagnostics</summary>

- **Transport.** UART carries structured observations. USB, TCP and RTSP support different capture and streaming setups. Frame numbers, dimensions and timestamps help align detections with video. JSONL records support replay.
- **Deployment research.** I'm studying how to split work between on-device perception, GPU inference with CUDA and TensorRT, and host tracking under ARM64 Linux.
- **Reliability.** Recorded sessions help reproduce dropped frames, disconnections and recovery. I compare frame age, processing latency and throughput. For prediction, the age of the image when a result arrives matters as much as frames per second.

</details>

#### Robotics · Robotics and autonomous systems

**Current research** connects motion prediction to planning. Object IDs, timestamps and image coordinates tie short trajectories to planning suggestions. Our team's offline grid simulations cover A* pathfinding, frontier exploration and coverage between crop rows. They provide a way to compare inspection routes.

**Next steps** start with calibrating the camera and mapping image coordinates into the robot's frame and studying how to combine camera, odometry and inertial measurements. With the team, I want to connect the RoboMaster C board, chassis controls and perception computer. I plan to study ROS 2 and Nav2 for autonomous inspection, cooperative navigation and coordination between robots.

### 03 · Alpha Mosaic

**An agent-native system for data analysis and quantitative research** · `v0.3.0-rc1 prerelease`

Which parts of a report come from the data, which are calculated, and which reflect an agent's interpretation? Alpha Mosaic connects each claim to its sources and calculations so readers can rerun the analysis and compare conclusions.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-dark.svg">
  <img src="assets/projects/alpha-architecture-light.svg" alt="Agent Skills call the application service through MCP. Structured evidence from external agents and deterministic factor and risk calculations feed a research report." width="100%">
</picture>

Five **Agent Skills** use MCP to call a shared application service. Agents divide up research tasks and compare interpretations. Adapters turn external results and their sources into structured evidence. Deterministic code computes factors and risk metrics, and the report records the inputs and assumptions.

<details>
<summary>External agents, task state and reproducible experiments</summary>

- **Orchestration.** The CLI and MCP share an `ApplicationService`. External agents run in separate processes. Adapters parse NDJSON events, and SQLite stores job state so other processes can retrieve progress and results.
- **Research tools.** OpenBB provides data access. A TradingAgents adapter brings external research into the same evidence model.
- **A worked example.** Using 250 aligned trading days of historical data, the study examines volatility, drawdowns and correlations with QuantStats, then builds a constrained minimum-volatility portfolio with PyPortfolioOpt. Input hashes and assumptions make the results reproducible.

[Research examples and tests](https://github.com/SiriZhao/alpha-mosaic/blob/v0.3.0-rc1/reports/ALPHA_MOSAIC_V0.3.0_DELIVERY.md) · [Evidence model](https://github.com/SiriZhao/alpha-mosaic/blob/v0.3.0-rc1/src/alphamosaic/reporting/external_evidence.py)

</details>

[Source](https://github.com/SiriZhao/alpha-mosaic) · [Prerelease](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.3.0-rc1) · [Architecture for this version](https://github.com/SiriZhao/alpha-mosaic/blob/v0.3.0-rc1/ARCHITECTURE.md)

### 04 · RecallForge Skill

**Interactive learning with Agent Skills** · `v3.0.0 released` · `Cross-platform compatibility validated`

I often understood a worked example, then got stuck at the same step on a new problem the next day. RecallForge Skill (RFS) maps course material into topics, teaches one module at a time and prompts active recall with original questions. It identifies the first step that went wrong, awards partial credit and schedules weak topics for another attempt.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/recallforge-loop-dark.svg">
  <img src="assets/projects/recallforge-loop-light.svg" alt="A topic map guides lessons, active recall, scored feedback and rolling retests. The saved state carries progress into the next session." width="100%">
</picture>

**Cross-model adaptation and teaching evaluations are complete.** I separated teaching rules, subject-specific strategies and host interactions. Learners can adjust the pace to their goals and time budget, then resume in a new session with a record of mistakes, mastery and upcoming reviews.

<details>
<summary>Learning state, host integration and evaluation methods</summary>

- Host adapters translate responses from native controls or text into a common set of learning events. A JSON Schema defines progress snapshots. Event replay checks scoring and session recovery.
- Original practice, follow-up variants and mock exams have distinct roles. Later modules revisit missed concepts with a new question to test transfer.
- The evaluation design covers **12 original scenarios and 15 dimensions**. Deterministic checks cover scoring and state recovery. Separate rubrics address the accuracy of explanations and the quality of exercises.

[Learning state schema](https://github.com/SiriZhao/recallforge-skill/blob/main/schemas/learning_state.schema.json) · [System architecture](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/architecture.md)

</details>

[Download](https://github.com/SiriZhao/recallforge-skill/releases/tag/v3.0.0) · [Source](https://github.com/SiriZhao/recallforge-skill) · [Evaluation methods](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/teaching-evaluation.md)

### 05 · C·Path

**Learn C by Doing · An interactive C workspace in the browser** · `Live on GitHub Pages`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-dark.svg">
  <img src="assets/projects/cpath-light.svg" alt="C·Path adds 13 and 29 to get 42. The workspace includes 48 original exercises and 240 local tests." width="100%">
</picture>

When I started learning C, I wanted the problem, my code and the result on one screen. In C·Path, you can choose an exercise, supply input, compile and run a program, and inspect standard output and compiler diagnostics. In the example below, `13 29` produces `42`. You can then run five local tests.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-practice-dark.png">
  <img src="assets/projects/cpath-practice-light.png" alt="C·Path running a two-integer sum in the browser. The editor, standard input, output of 42 and local test status are visible." width="100%">
</picture>

**48 original exercises and 240 local tests.** Sandrun/xcc runs C programs in a sandbox using an iframe and a Web Worker. The runner reports compiler errors, timeouts, exit codes and output separately, which helps learners pinpoint what went wrong.

[Start practicing](https://sirizhao.github.io/c-path/) · [Try adding two integers](https://sirizhao.github.io/c-path/#/practice/orig-sum-two-integers) · [Source](https://github.com/SiriZhao/c-path)

<details>
<summary>Learning path, browser runtime and both interface themes</summary>

Exercises follow topics from expressions and loops to arrays, functions and pointers, with hints along the way. React 19, TypeScript and Vite power the responsive interface. The browser's localStorage keeps drafts, test progress and study history on the device.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-home-dark.png">
  <img src="assets/projects/cpath-home-light.png" alt="The C·Path dashboard links to the learning path, question bank and practice workspace" width="100%">
</picture>

[Light theme](assets/projects/cpath-home-light.png) · [Dark theme](assets/projects/cpath-home-dark.png) · [Browser runtime](https://github.com/SiriZhao/c-path/blob/main/src/lib/runtime/browser-adapter.ts)

</details>

## Technical toolkit

#### Programming and software systems

- **Languages and CS fundamentals.** I use Python for algorithms and experiments, C to study pointers, memory and data structures, JavaScript and TypeScript for interactive interfaces, and SQL to query learning and research records.
- **Application architecture.** CleanText combines React and Vite with a Tauri 2 Rust host that talks to a Python engine over IPC. RecallForge AI exposes a REST API through FastAPI and processes course material and study packs asynchronously.
- **Documents and product design.** I work with Markdown ASTs, OOXML, DOCX, OMML and LaTeX to preserve document structure, and OCR to extract text from scans. Interface work includes multilingual typography, keyboard interaction, responsive layouts and theme design.

#### AI and research computing

- **Language models.** I build writing tools that call LLM APIs or run local GGUF models with llama.cpp. Structured output lets the application present suggestions for editing.
- **Agent systems.** Agent Skills organize tasks, MCP connects tools, and Pydantic and JSON Schema define inputs and outputs. Isolated processes, event logs and SQLite support multi-agent orchestration and context recovery.
- **Data and experiments.** I use NumPy and pandas for numerical analysis and time-series alignment, JSONL for frame-by-frame replay, and OpenBB, QuantStats and PyPortfolioOpt for data access, risk analysis and portfolio experiments.

#### Intelligent devices and engineering practice

- **Vision and algorithms.** I use OpenCV and YOLO detections to study data association, Kalman filtering and multi-model trajectory prediction. Replaying identical inputs lets me compare errors, prediction horizons and processing costs.
- **Embedded systems and robotics.** My edge computing research spans the K230, CanMV and Jetson Orin NX. I study UART, USB, TCP and RTSP data paths. Offline simulations help me explore spatial mapping and path planning.
- **Testing and delivery.** I use pytest, Vitest and Playwright for algorithm, interface and end-to-end tests, plus Ruff and Pyright for static checks. Git, shell scripts, PowerShell, Docker and GitHub Actions support Linux environments, cross-platform builds, regression tests and releases.

## Areas of interest

#### How software helps people solve problems

- **Applied AI.** How can writing and study tools produce results people can understand, edit and reuse?
- **AI agents and multi-agent systems.** How can agents share context, preserve disagreements and provide evidence for decisions?
- **Software systems and algorithm engineering.** How do you turn an experimental algorithm into testable software that runs across devices?

#### How machines perceive and act

- **Computer vision and intelligent perception.** How can a tracker maintain identity and estimate motion through occlusion and noisy observations?
- **Embedded systems and edge AI.** Which tasks belong on the device given the available compute, power and latency budget?
- **Robotics and intelligent machines.** How do you debug vision, electronics, mechanics and control on a common timeline?

#### Applications I want to explore further

- **Intelligent driving and autonomous systems.** Study sensor fusion, trajectory prediction and planning in dynamic environments.
- **Smart and precision agriculture.** Draw on agronomy to study perception, inspection and coverage between crop rows.
- **Intelligent manufacturing and industrial automation.** Explore machine vision for in-line inspection, coordination between machines and process feedback.

## Learning and engineering

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/learning-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/learning-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/learning-dark.svg">
  <img src="assets/profile/learning-light.svg" alt="Explore, learn, design, experiment, build, validate and iterate" width="100%">
</picture>

I often start with a small example I can reproduce. If I import a Word paragraph containing a fraction and export it again, can I still edit the equation? The same example helps me understand the file format and gives me a regression test.

I use specifications and examples to define expected behavior, then work with AI tools to explore references, compare designs and extend test coverage. I keep experimental inputs with the evaluation method and publish runnable examples and documentation alongside open-source releases.

## Other projects

- [**RecallForge AI**](https://github.com/SiriZhao/recallforge-ai) · A standalone study workspace that extracts material from PDFs and scans, links it back to the source and supports mock exams and Anki export. [v0.6.0](https://github.com/SiriZhao/recallforge-ai/releases/tag/v0.6.0)
- [**Meridian Alpha**](https://github.com/SiriZhao/meridian-alpha) · A portfolio research tool that connects market data, structured research and risk checks in a simulated SQLite ledger so each decision can be revisited.

## Open source and collaboration

I'm open to research collaborations and internships in applied AI, software systems, computer vision, embedded computing and robotics. I also welcome issues, documentation improvements and code contributions on my projects.

## GitHub activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
  <img src="assets/generated/activity-light.svg" alt="The three most recently pushed public, non-fork repositories, with dates in UTC" width="100%">
</picture>

[Public repositories](https://github.com/SiriZhao?tab=repositories) · [Activity updates](https://github.com/SiriZhao/SiriZhao/actions/workflows/activity.yml)

## Connect

<p align="center">Have a piece of code to share, an experiment to revisit or a problem we could solve together? I'd love to hear from you.</p>
<p align="center"><a href="https://github.com/SiriZhao">@SiriZhao</a> · <a href="https://github.com/SiriZhao/CleanText-Studio/discussions">Project discussions</a> · <a href="#about-me">Back to top ↑</a></p>
