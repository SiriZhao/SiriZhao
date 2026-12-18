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

I wanted to keep editing the equations in my lab notes after exporting them to Word. While learning shortest paths, I wanted to see exactly when a distance changed. Those questions led me to build and open-source **CleanText Studio** and **CodeTrail**.

My work in **applied AI and intelligent systems** spans software and robotics. In **Alpha Mosaic**, agents compare hypotheses against the same data. My undergraduate research project, **PestMotion**, combines computer vision and embedded computing to predict where a moving object will be by the time a robot processes a camera frame.

## Featured projects

01 [**CleanText Studio**](#01--cleantext-studio) · Documents · v3.5.0<br>
02 [**PestMotion**](#02--pestmotion) · Phase I integration complete<br>
03 [**CodeTrail**](#03--codetrail) · Learn to code · v2.0.0<br>
04 [**Alpha Mosaic**](#04--alpha-mosaic) · Quant research · v0.6.0<br>
05 [**RecallForge Skill**](#05--recallforge-skill) · AI tutoring · v3.0.0

### 01 · CleanText Studio

**A local-first workspace for documents and AI writing** · `v3.5.0 stable`

A leaf covers 12,800 pixels in a photograph. At 40 pixels per centimetre, that works out to 8 cm². When I export these Markdown notes to Word, CleanText recovers a table with a missing separator row and turns the calculation into an editable equation.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-35-conversion-dark.png">
  <img src="assets/projects/cleantext-35-conversion-light.png" alt="CleanText Studio v3.5.0 Web shows the Markdown source alongside a restored four-row, three-column table and a leaf area calculation of 8 cm²." width="100%">
</picture>

**Desktop and Web** share a Rust table parser. You can queue up to 100 files and keep a separate draft for each. The document engine uses deterministic rules to preserve structure across Markdown, TXT and DOCX conversions. For revisions, I use **Prompt Studio** to refine writing instructions. On desktop, I can run them locally with llama.cpp or choose a cloud model.

I use **Desktop** for longer documents and **Web** for quick conversions in a browser. **JingWen** brings cleanup to WeChat, and **Anna Edition** integrates the same workflow into an AI workspace.

[Download for Windows, macOS or Linux](https://github.com/SiriZhao/CleanText-Studio/releases/tag/v3.5.0) · [Open the web app](https://sirizhao.github.io/CleanText-Studio/) · [Source](https://github.com/SiriZhao/CleanText-Studio)

<details>
<summary>Architecture and product design across Desktop, Web, WeChat and Anna</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-ecosystem-dark.svg">
  <img src="assets/projects/cleantext-ecosystem-light.svg" alt="The CleanText family includes Desktop, Web, the JingWen WeChat Mini Program and Anna Edition" width="100%">
</picture>

- **Cross-platform architecture.** Both apps share a React 19 interface in 12 languages. The Tauri 2 host communicates with a Python sidecar over JSON Lines. The desktop engine calls a native Rust library. A Web Worker loads the same scanner compiled to WebAssembly.
- **Documents and automation.** Markdown syntax trees and Word equations in OMML feed into a document tree that preserves fractions, superscripts and subscripts. The `cts` CLI and the local `cts-mcp` server expose the conversion engine to scripts and agents.
- **JingWen v2.0.0** supports local history and Word export. [WeChat code](assets/projects/cleantext-wechat-code.webp) · [Features](assets/projects/cleantext-wechat-features.webp) · [Version details](assets/projects/cleantext-wechat-about.webp)
- **Anna Edition** uses Executa for file and model access. It imports, restructures and exports DOCX files. The app has been submitted for store review.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-architecture-dark.svg">
  <img src="assets/projects/cleantext-architecture-light.svg" alt="The Python sidecar calls a native Rust table scanner. The Web Worker runs the same scanner compiled to WebAssembly." width="100%">
</picture>

[Document engine](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/architecture/structure-core.md) · [CLI and MCP](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/AUTOMATION.md) · [Rust source](https://github.com/SiriZhao/CleanText-Studio/blob/main/engine/src/lib.rs)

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

**Team simulations.** In ROS 2 Jazzy and Gazebo Harmonic, our team fused wheel odometry and IMU readings with an extended Kalman filter, mapped the environment with SLAM Toolbox and navigated with Nav2. After reloading the map, the robot localized itself with AMCL and reached the goal again. Separate 2D grid experiments cover A* pathfinding, crop-row inspection and replanning around moving obstacles.

**Next steps.** I want to map image coordinates into the robot's frame and combine camera, odometry and inertial data to study how predictions can guide planning. Our integration plans connect the perception computer, RoboMaster C board and chassis controls for autonomous inspection and multi-robot coordination.

### 03 · CodeTrail

**A bilingual programming workspace in the browser** · `v2.0.0`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-dark.svg">
  <img src="assets/projects/codetrail-light.svg" alt="CodeTrail shortest path example. Going from 0 to 1 costs 9 directly or 3 via node 2." width="100%">
</picture>

I like to predict what a program will print, change one line and see what happens. In **CodeTrail**, you can write code, run tests and step through algorithms in the browser. It covers **38 programming and query languages** alongside hands-on HTML and CSS projects. Eight study plans guide learners through a library of 500 chapters and 1,320 exercises.

[Open CodeTrail](https://sirizhao.github.io/code-trail/?lang=en) · [Trace a shortest path](https://sirizhao.github.io/code-trail/?lang=en#/courses/dsa-17) · [Try “Cheapest fare”](https://sirizhao.github.io/code-trail/?lang=en#/practice/dsa-dijkstra) · [Source](https://github.com/SiriZhao/code-trail)

The direct trip from node 0 to node 1 costs 9. A connection via node 2 costs 1 + 2. In the shortest path lesson, select **Change inputs → Run trace** and drag the slider to see when the distance drops from 9 to 3. Try changing the fares to make the direct trip cheaper.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-en-dark.png">
  <img src="assets/projects/codetrail-en-light.png" alt="Step 5 of the shortest path lesson. The Python program updates the distance to node 1 from 9 to 3 via node 2." width="100%">
</picture>

<details>
<summary>Algorithm traces, browser runtimes and a Python project</summary>

- **Follow the algorithm.** In 20 lessons, Python examples record the program state at each step. The 100 algorithm problems accept answers in 37 languages and include reference solutions in ten.
- **Run the code.** React 19, TypeScript and Vite load lessons and runtimes on demand. Eight languages run in the browser using isolated Web Workers. C uses xcc-wasm, and Python runs on a WebAssembly build of CPython.
- **Compare results.** The 804 programming and query exercises include 5,037 input/output cases, with 216 separate checks for web exercises. Each language keeps its own draft so you can compare implementations later.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-project-en-dark.png">
  <img src="assets/projects/codetrail-project-en-light.png" alt="The Python name badge project with the exercise, code editor and results for six test cases." width="100%">
</picture>

[Make a name badge](https://sirizhao.github.io/code-trail/?lang=en#/practice/project-python-badge) · [Architecture](https://github.com/SiriZhao/code-trail/blob/v2.0.0/docs/architecture.md) · [Runtime](https://github.com/SiriZhao/code-trail/blob/v2.0.0/docs/runtime.md) · [Download v2.0.0](https://github.com/SiriZhao/code-trail/releases/tag/v2.0.0)

</details>

### 04 · Alpha Mosaic

**A quantitative research workspace for AI agents** · `v0.6.0 released`

What happens if a portfolio keeps a stock that slips just below the selection cutoff? I tested a rank buffer that gives eligible holdings a little more room. Turnover fell in **all 60 historical comparisons**. In **42 cases**, net returns rose. In **20 cases**, the strategy beat its benchmark (SPY) in a greater number of time windows.

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/projects/alpha-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-dark.svg">
  <img src="assets/projects/alpha-architecture-light.svg" alt="One Agent Skill and 10 MCP tools. In 60 historical comparisons, the rank buffer lowered turnover in 60, raised net returns in 42 and increased the number of wins against SPY in 20." width="100%">
</picture>

Codex, Claude Code and OpenCode share one **Agent Skill** and **10 local MCP tools**. Agents can retrieve evidence and replay competing hypotheses against a common snapshot. With v0.6.0, I can combine price trends with earnings from 10-K filings, freeze a model portfolio and follow it for the next 63 trading days.

[Compare strategies](https://sirizhao.github.io/alpha-mosaic/#selection) · [Selection study](https://github.com/SiriZhao/alpha-mosaic/blob/v0.6.0/docs/reference/selection-study.md) · [Source](https://github.com/SiriZhao/alpha-mosaic) · [Download v0.6.0](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.6.0)

<details>
<summary>Research architecture, scenario comparisons and multi-agent collaboration</summary>

- **Orchestration.** The host coordinates research and review. The CLI and MCP share an `ApplicationService` that handles data alignment, risk calculations and strategy replay with deterministic code.
- **Paired replays.** I keep the universe, start date and costs fixed and vary the rank buffer. In a separate [slippage study](https://github.com/SiriZhao/alpha-mosaic/blob/v0.6.0/docs/research-walkthrough.md), `research_scenario` replays 502 trading days to isolate how execution prices affect returns in each window.
- **Research notes.** The agent can save a hypothesis, evidence and counterexamples with `research_note`, then retrieve them with `research_recall` to compare against new observations.

[Architecture](https://github.com/SiriZhao/alpha-mosaic/blob/v0.6.0/ARCHITECTURE.md) · [Skill](https://github.com/SiriZhao/alpha-mosaic/blob/v0.6.0/skills/alphamosaic/SKILL.md) · [Scenario implementation](https://github.com/SiriZhao/alpha-mosaic/blob/v0.6.0/src/alphamosaic/core/agent_evidence.py)

</details>

### 05 · RecallForge Skill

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

## Technical toolkit

| Area | Tools and how I use them |
| --- | --- |
| **Code** | `Python` `C` `JavaScript` `TypeScript` `SQL`<br>In CodeTrail I trace algorithms step by step and compare implementations across languages. |
| **AI apps** | `LLM APIs` `llama.cpp` `GGUF`<br>CleanText shows edits from local and cloud models alongside the original text. |
| **Agents** | `Agent Skills` `MCP` `Pydantic` `JSON Schema` `SQLite`<br>MCP tools replay research scenarios in Alpha Mosaic. Structured snapshots carry progress between RecallForge sessions. |
| **Vision** | `OpenCV` `YOLO` `Kalman` `IMM`<br>I replay footage to compare tracking accuracy and trajectory errors across prediction horizons. |
| **Edge** | `K230` `CanMV` `Jetson Orin NX` `ARM64 Linux` `UART` `RTSP`<br>I align video and detections to measure capture, transport and inference latency. |
| **Robotics** | `ROS 2 Jazzy` `Gazebo Harmonic` `EKF` `SLAM Toolbox` `Nav2` `AMCL`<br>Our team fuses odometry and inertial data in simulation to study mapping, relocalization and obstacle avoidance. |
| **Systems** | `React 19` `Vite` `Tauri 2` `Rust` `FastAPI` `Web Workers` `WebAssembly`<br>CleanText compiles the same Rust scanner into a native desktop library and a browser module. |
| **Docs** | `Markdown AST` `OOXML` `DOCX` `OMML` `LaTeX` `OCR`<br>I preserve equations and tables across formats and extract course material from scans. |
| **Data** | `NumPy` `pandas` `OpenBB` `QuantStats` `PyPortfolioOpt`<br>I align 10-K filings with prices by filing date to compare turnover, drawdown and net returns across selection rules. |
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
