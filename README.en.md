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

How do you keep an equation editable when you export a set of notes to Word? If an AI agent changes one assumption in an experiment, how can you isolate its effect? By the time a robot processes a camera frame, how far has the subject moved?

These questions shape my open-source projects and undergraduate research. I build **AI applications and multi-agent systems** and study **computer vision, motion prediction and embedded computing** to understand how algorithms behave on real devices.

## Featured projects

01 [**CleanText Studio**](#01--cleantext-studio) · Documents · v3.0.0<br>
02 [**PestMotion**](#02--pestmotion) · Phase I integration complete<br>
03 [**Alpha Mosaic**](#03--alpha-mosaic) · Quant research · v0.5.0<br>
04 [**RecallForge Skill**](#04--recallforge-skill) · AI tutoring · v3.0.0<br>
05 [**C·Path**](#05--cpath) · 12 chapters · 200 C exercises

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
  <img src="assets/profile/pestmotion-architecture-light.svg" alt="PestMotion estimates motion from visual detections. The team studies mapping and navigation in ROS 2 and Gazebo." width="100%">
</picture>

#### Algorithm · Motion intelligence

The tracker converts detections from different sources into timestamped frames and matches objects across frames. A Kalman filter combines each observation with the previous motion estimate to update position and velocity. This keeps the trajectory useful even when the detection box jitters.

Can a predictor that combines motion models anticipate a turn more accurately than a constant-velocity baseline? I replay the same sequence through individual models and an interacting multiple model (IMM) estimator. I compare errors during **straight motion, acceleration and turns**, then measure how those errors change with the prediction horizon.

<details>
<summary>Tracking identities, selecting models and calibrating predictions</summary>

- **Data association.** Mahalanobis distance narrows the set of plausible matches. A global assignment step resolves competing matches across tracks. Track histories make it possible to study missed detections, reappearances and identity switches.
- **Motion models.** I compare constant velocity (CV), constant acceleration (CA) and a simplified turning model (CTRV-lite). The IMM estimator blends these motion hypotheses. An adaptive selector switches predictors as motion changes.
- **Shadow evaluation.** The baseline and alternative models process the same observations in parallel. Once observations for each forecast time arrive, I compare position errors and interval coverage at each horizon.
- **Multi-scale prediction.** I align irregular observations by timestamp. For each track and prediction horizon, recent errors determine the weight of each time scale. I compare the result with the constant-velocity baseline.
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
- **Vision experiments.** I compare full-frame and cropped detections on recorded video, merge duplicate boxes and use successive observations to confirm an object before passing its image coordinates to the tracker.
- **Deployment research.** I'm studying how to split work between on-device perception, GPU inference with CUDA and TensorRT, and host tracking under ARM64 Linux.
- **Reliability.** Recorded sessions help reproduce dropped frames, disconnections and recovery. I compare frame age, processing latency and throughput. For prediction, the age of the image when a result arrives matters as much as frames per second.

</details>

#### Robotics · Robotics and autonomous systems

**From perception to planning.** The robotics workbench replays detections and short-term trajectories together. Object IDs, timestamps and image coordinates let us trace each prediction back to the observation that informed it.

**Team simulations.** In ROS 2 Jazzy and Gazebo Harmonic, our team mapped the environment with SLAM Toolbox and navigated with Nav2. After reloading the map, the robot localized itself with AMCL and reached the goal again. Separate 2D grid experiments cover A* pathfinding, crop-row inspection and replanning around moving obstacles.

**Next steps.** I want to map image coordinates into the robot's frame and combine camera, odometry and inertial data to study how predictions can guide planning. Our integration plans connect the perception computer, RoboMaster C board and chassis controls for autonomous inspection and multi-robot coordination.

### 03 · Alpha Mosaic

**Quantitative research inside an AI agent** · `v0.5.0 released`

How much does a strategy change if every trade fills at a slightly worse price? I used Alpha Mosaic to run a controlled comparison. With the same prices and five out-of-sample windows, raising one-way slippage from 5 to 10 basis points changed the simulated compounded net return from **6.85%** to **6.42%**.

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/projects/alpha-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-dark.svg">
  <img src="assets/projects/alpha-architecture-light.svg" alt="One Agent Skill uses 10 MCP tools to compare simulated net returns under two slippage assumptions on the same snapshot." width="100%">
</picture>

Codex, Claude Code and OpenCode share one **Agent Skill**. It connects to **10 local MCP tools** for price data, factor calculations, evidence retrieval and strategy replay. A saved snapshot gives collaborating agents a common set of observations to interpret and discuss.

[Interactive demo](https://sirizhao.github.io/alpha-mosaic/) · [Research notebook](https://github.com/SiriZhao/alpha-mosaic/blob/v0.5.0/docs/research-walkthrough.md) · [Source](https://github.com/SiriZhao/alpha-mosaic) · [Download v0.5.0](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.5.0)

<details>
<summary>Research architecture, scenario comparisons and multi-agent collaboration</summary>

- **Orchestration.** The host coordinates research and review. The CLI and MCP share an `ApplicationService` that handles data alignment, risk calculations and strategy replay with deterministic code.
- **Scenario comparisons.** The agent can retrieve individual records with `research_evidence`. In this study, `research_scenario` reuses a snapshot of 502 trading days to isolate the effects of fees or slippage in each window.
- **Research notes.** The agent can save a hypothesis, evidence and counterexamples with `research_note`, then retrieve them with `research_recall` to compare against new observations.

[Architecture](https://github.com/SiriZhao/alpha-mosaic/blob/v0.5.0/ARCHITECTURE.md) · [Skill](https://github.com/SiriZhao/alpha-mosaic/blob/v0.5.0/skills/alphamosaic/SKILL.md) · [Scenario implementation](https://github.com/SiriZhao/alpha-mosaic/blob/v0.5.0/src/alphamosaic/core/agent_evidence.py)

</details>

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

**Learn C by Doing · A C workspace in the browser** · `v1.0.0 · GitHub Pages`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-dark.svg">
  <img src="assets/projects/cpath-light.svg" alt="C·Path has 12 chapters, 200 exercises and 1,323 local tests. The example adds 13 and 29 to get 42." width="100%">
</picture>

When I learn C, I like to change one line, predict the output and run the program. I built C·Path around that habit. It now has **12 interactive chapters, 200 original exercises and 1,323 local tests**. From the first line of output to pointers and dynamic memory, you can edit, compile and run each chapter's examples in your browser.

[Start the first exercise](https://sirizhao.github.io/c-path/#/practice/orig-hello-world) · [Dashboard](https://sirizhao.github.io/c-path/) · [Exercise bank](https://sirizhao.github.io/c-path/#/bank) · [Source](https://github.com/SiriZhao/c-path)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-practice-dark.png">
  <img src="assets/projects/cpath-practice-light.png" alt="C·Path running the two-integer sum in CodeMirror. Local tests pass, and the program prints 42 for inputs 13 and 29." width="100%">
</picture>

Try [adding two integers](https://sirizhao.github.io/c-path/#/practice/orig-sum-two-integers). Enter `13 29` to get `42`, then run the five local tests. The CodeMirror editor sits beside the results. Compiler diagnostics point to the relevant line, and learners can compare actual and expected output character by character.

<details>
<summary>Compiling in the browser, practice trails and interface themes</summary>

- **Compilation and execution.** An isolated iframe starts a Web Worker that compiles C with xcc-wasm. The runner can reuse compiled code for identical source. Each test gets a fresh WebAssembly instance, memory, standard streams and temporary filesystem.
- **Practice and review.** React 19, TypeScript and Vite load lessons and the workspace on demand. On a phone, learners switch between the problem, code and results. Drafts and progress stay in the browser and can be backed up and restored as JSON.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-home-dark.png">
  <img src="assets/projects/cpath-home-light.png" alt="C·Path dashboard with chapters, topics, progress and recent exercises" width="100%">
</picture>

[Six practice trails](https://github.com/SiriZhao/c-path/blob/main/docs/practice-trails.md) · [Runtime design](https://github.com/SiriZhao/c-path/blob/main/docs/runtime.md) · [Compiler worker](https://github.com/SiriZhao/c-path/blob/main/src/lib/runtime/worker.js) · [Light](assets/projects/cpath-home-light.png) · [Dark](assets/projects/cpath-home-dark.png)

</details>

## Technical toolkit

| Area | Tools and how I use them |
| --- | --- |
| **Code** | `Python` `C` `JavaScript` `TypeScript` `SQL`<br>I study pointers and data structures in C and use Python for algorithms and experiments. |
| **AI apps** | `LLM APIs` `llama.cpp` `GGUF`<br>CleanText shows edits from local and cloud models alongside the original text. |
| **Agents** | `Agent Skills` `MCP` `Pydantic` `JSON Schema` `SQLite`<br>I structure research evidence in Alpha Mosaic and save learning progress in RecallForge. |
| **Vision** | `OpenCV` `YOLO` `Kalman` `IMM`<br>I replay footage to compare tracking accuracy and trajectory errors across prediction horizons. |
| **Edge** | `K230` `CanMV` `Jetson Orin NX` `ARM64 Linux` `UART` `RTSP`<br>I align video and detections to measure capture, transport and inference latency. |
| **Robotics** | `ROS 2 Jazzy` `Gazebo Harmonic` `SLAM Toolbox` `Nav2` `AMCL`<br>Our team simulates mapping, relocalization and obstacle avoidance. |
| **Systems** | `React 19` `Vite` `Tauri 2` `Rust` `FastAPI` `WebAssembly`<br>Python sidecars and Web Workers keep desktop and browser interfaces responsive. |
| **Docs** | `Markdown AST` `OOXML` `DOCX` `OMML` `LaTeX` `OCR`<br>I preserve equations and tables across formats and extract course material from scans. |
| **Data** | `NumPy` `pandas` `OpenBB` `QuantStats` `PyPortfolioOpt`<br>I align time series, compute risk metrics and test assumptions on the same data. |
| **DevOps** | `Git` `GitHub Actions` `Docker` `pytest` `Vitest` `Playwright` `Ruff` `Pyright`<br>Shell and PowerShell scripts connect static checks, regression tests and cross-platform builds. |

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

## GitHub contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
  <img src="assets/generated/activity-light.svg" alt="A blue snake collects teal squares across my GitHub contribution calendar for the past year" width="100%">
</picture>

[Explore my repositories](https://github.com/SiriZhao?tab=repositories)

## Connect

<p align="center">Have a piece of code to share, an experiment to revisit or a problem we could solve together? I'd love to hear from you.</p>
<p align="center"><a href="https://github.com/SiriZhao">@SiriZhao</a> · <a href="https://github.com/SiriZhao/CleanText-Studio/discussions">Project discussions</a> · <a href="#about-me">Back to top ↑</a></p>
