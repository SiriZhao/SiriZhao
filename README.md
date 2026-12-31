<p align="right"><strong>English</strong> · <a href="README.zh-CN.md">简体中文</a> · <a href="https://sirizhao.github.io/">Portfolio ↗</a></p>

<div>
<a href="https://sirizhao.github.io/"><picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/hero-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/hero-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/hero-dark.svg">
  <img src="assets/profile/hero-light.svg" alt="Siri Zhao · Nanjing Agricultural University, 2025 cohort · AI Agent / Robotics / Software" width="100%">
</picture></a>
</div>

<p align="center"><strong>Undergraduate Lifelong&nbsp;learner Interdisciplinary&nbsp;explorer Open‑source&nbsp;contributor</strong></p>

<p align="center"><a href="#user-content-featured-projects">Projects</a>&nbsp;·&nbsp;<a href="#user-content-02--pestmotion">Research</a>&nbsp;·&nbsp;<a href="#user-content-technical-toolkit">Toolkit</a>&nbsp;·&nbsp;<a href="#user-content-open-source-contributions">Open source</a>&nbsp;·&nbsp;<a href="#user-content-areas-of-interest">Interests</a>&nbsp;·&nbsp;<a href="#user-content-connect">Contact</a></p>

## About me

I'm **Siri Zhao**, an undergraduate at **Nanjing Agricultural University** (2025 cohort). I major in **Agronomy** and minor in **Computer Science and Technology**.

I build tools I wish I had in class. **CleanText Studio** lets me keep editing the equations in my lab notes after I export them to Word. In **CodeTrail**, I can change the input to an algorithm and see exactly which step takes a different turn.

In **PestMotion**, my undergraduate research project, I study how agricultural robots follow small, moving targets among leaves. That work brings together **computer vision, embedded systems and robotics**. I’m also interested in how AI agents can test competing ideas against the same evidence.

## Featured projects

01 [**CleanText Studio**](#user-content-01--cleantext-studio) · Documents · v3.5.0<br>
02 [**PestMotion**](#user-content-02--pestmotion) · Agricultural robotics · [Tracking demo](https://sirizhao.github.io/#identity)<br>
03 [**CodeTrail**](#user-content-03--codetrail) · Coding practice · v2.2.0<br>
04 [**Alpha Mosaic**](#user-content-04--alpha-mosaic) · Quant research · v0.8.0<br>
05 [**RecallForge Skill**](#user-content-05--recallforge-skill) · AI tutoring · v3.0.0

### 01 · CleanText Studio

**A local-first editor for documents and AI-assisted writing** · `v3.5.0 stable`

A leaf covers 12,800 pixels in a photo taken at 40 pixels per centimeter. That gives me a leaf area of **8 cm²**. When I move these notes from Markdown to Word, CleanText reconstructs the table from the rows I pasted and turns the calculation into an equation I can edit.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-35-conversion-dark.png">
  <img src="assets/projects/cleantext-35-conversion-light.png" alt="CleanText Studio v3.5.0 Web shows the Markdown source alongside a restored four-row, three-column table and a leaf area calculation of 8 cm²." width="100%">
</picture>

The **desktop and web apps** share a Rust table parser. Both convert Markdown, plain text and DOCX files, with a separate draft for each of up to 100 files in the queue. I use **Prompt Studio** to try out editing instructions and save the ones I like. On desktop, I can run a local model with llama.cpp or connect to a cloud provider.

I use **Desktop** for longer documents and **Web** for quick conversions. **JingWen** brings the editor to WeChat, and **Anna Edition** lets people work with documents inside an AI workspace.

[Download for Windows, macOS or Linux](https://github.com/SiriZhao/CleanText-Studio/releases/tag/v3.5.0) · [Open the web app](https://sirizhao.github.io/CleanText-Studio/) · [Source](https://github.com/SiriZhao/CleanText-Studio)

<details>
<summary>How the four editions handle documents</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-ecosystem-dark.svg">
  <img src="assets/projects/cleantext-ecosystem-light.svg" alt="The CleanText family includes Desktop, Web, the JingWen WeChat Mini Program and Anna Edition" width="100%">
</picture>

- **Desktop and Web.** Both use the same React 19 interface in 12 languages. On desktop, a Tauri 2 host sends jobs to a Python sidecar over JSON Lines. Python calls the native Rust scanner. In the browser, a Web Worker runs the same scanner compiled to WebAssembly.
- **Conversion and automation.** The engine maps Markdown and Word’s OMML equations into a document tree, keeping fractions, superscripts and subscripts intact. Scripts and agents can use the same engine through the `cts` command line or the local `cts-mcp` server.
- **In development.** For [v3.5.1](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/release/v3.5.1.en.md), I’m working on Word export so measurements such as 8 cm² stay in the sentence where I wrote them.
- **JingWen v2.0.0** supports local history and Word export. [WeChat code](assets/projects/cleantext-wechat-code.webp) · [Features](assets/projects/cleantext-wechat-features.webp) · [Version details](assets/projects/cleantext-wechat-about.webp)
- **Anna Edition** uses Executa for file and model access. It imports, restructures and exports DOCX files. The app has been submitted for store review.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-architecture-dark.svg">
  <img src="assets/projects/cleantext-architecture-light.svg" alt="The Python sidecar calls a native Rust table scanner. The Web Worker runs the same scanner compiled to WebAssembly." width="100%">
</picture>

[Document engine](https://github.com/SiriZhao/CleanText-Studio/blob/v3.5.0/docs/architecture/structure-core.md) · [CLI and MCP](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/AUTOMATION.md) · [Rust source](https://github.com/SiriZhao/CleanText-Studio/blob/v3.5.0/engine/src/lib.rs)

</details>

### 02 · PestMotion

**Undergraduate research in agricultural robotics** · `Phase I on-device integration complete`

Two insects disappear behind a leaf. A moment later, one emerges on each side. **Did they pass each other or turn back?** A robot inspecting a crop row needs to keep track of which insect is which, then estimate where to look when the next frame arrives.

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/pestmotion-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-dark.svg">
  <img src="assets/profile/pestmotion-architecture-light.svg" alt="PestMotion research spans dual-camera detection, short-term motion forecasts and simulated robot navigation between crop rows." width="100%">
</picture>

#### Algorithm · Keeping a target’s identity through a turn

I replay pairs of simulated trajectories and vary the gap between the targets, the sampling rate and the jitter in their detected positions. The same two dots can tell different stories. I use **IDF1** to measure how consistently the tracker keeps the right identity, then step through a close encounter to find the frame where the labels change.

I integrated multi-scale prediction into the workbench on **Jetson Orin NX**. I can now replay a sequence of detections and compare each forecast with what the camera saw a few frames later.

[Try both paths behind the leaf](https://sirizhao.github.io/#identity) · [Explore the prediction horizon](https://sirizhao.github.io/#research)

**When does the forecast turn downward?**

<div>
<a href="https://sirizhao.github.io/#jump"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-studio-dark.png">
  <img src="assets/profile/pestmotion-studio-light.png" alt="An insect descends past the top of its arc. A blue trail traces its flight and three orange dots mark forecasts. The chart plots vertical position over time." width="100%">
</picture></a>
</div>

[Watch the jump and landing · 15 s](https://sirizhao.github.io/#jump) · [MP4](assets/profile/pestmotion-workbench.mp4)

The blue line traces the jump. Orange dots mark the model’s forecasts 50, 100 and 250 ms ahead. On the quarter-speed replay, compare the blue line with the open circles on the chart. Each circle marks a prediction made 100 ms earlier.

<details>
<summary>How I match detections and compare predictors</summary>

- **Association.** I use Mahalanobis distance to find plausible matches, assign detections across all tracks together and update position and velocity with a Kalman filter.
- **Motion models.** I compare constant velocity (CV), constant acceleration (CA) and a simplified turning model (CTRV-lite). An interacting multiple model (IMM) estimator blends these hypotheses. An adaptive selector can switch predictors as the motion changes.
- **Multi-scale prediction.** A short history picks up a sudden turn. A longer one smooths out jitter. The predictor adjusts the weights for each target and forecast horizon using recent errors.
- **Shadow evaluation.** I run predictors side by side on the same observations, then check position error and how often later observations fall inside each prediction interval.

</details>

#### Vision · Two cameras, four views

The full frame shows where an insect is on a plant. A closer crop makes small targets easier to spot. In our latest hardware tests, the **Kendryte K230** streamed two **1080p** feeds to the Jetson. For each frame, we ran detection on the full image and one crop, merged overlapping boxes and updated the track once.

The Windows workbench shows both feeds side by side. I can trace a box back to its source frame and use the timestamps to see where delays build up between image capture and inference.

<details>
<summary>From the K230 to the Jetson and back to a recorded frame</summary>

- **Capture and transport.** The K230 runs CanMV and sends H.264 video over USB. I also work with UART for structured observations and TCP and RTSP for network streams.
- **Edge inference.** The Jetson decodes each feed with NVDEC. TensorRT and CUDA Graphs run the full image and crop as a pair. I keep the tracking state separate for each camera and use OpenCV to inspect frames and YOLO detections.
- **Replay.** I keep the original timestamps when exporting video and match the frames to JSONL records. That lets me revisit a delayed detection or compare what the two cameras saw during a turn.

</details>

#### Robotics · When should the robot look again?

Suppose a robot predicts a target’s position 100 ms ahead. If the message takes 60 ms to reach the planner, it has 40 ms to act. In **ROS 2 and DDS** replay experiments, I pause one of two simulated streams, then compare send and receive times as the streams recover. I’m looking for gaps followed by a burst of old observations.

**In simulation**, our team combined wheel odometry and IMU readings with an extended Kalman filter in Gazebo. We built a map with SLAM Toolbox, localized the robot with AMCL and used Nav2 to return to a goal. In grid simulations we used A* to study crop-row inspection and replanning around moving obstacles.

**Next**, I want to map a target’s position from the image into the robot’s coordinate frame. For a crop inspection robot, I’d like to compare two choices when a leaf blocks the view — wait for the target to reappear or move to a better viewpoint. Our team plans to integrate the perception computer, RoboMaster C board and chassis controller.

### 03 · CodeTrail

**Learn programming in English or Chinese, right in the browser** · `v2.2.0`

I built CodeTrail so I could change a few lines, run the program and see exactly where the result changed. It now covers **41 subjects**, with **944 lessons, 3,064 exercises and 166 mock exams**. The latest edition adds **18 illustrated guides** in each language and a printable workbook.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-dark.svg">
  <img src="assets/projects/codetrail-light.svg" alt="Inserting 7 at index 2 moves 12, 9 and 8 one place to the right." width="100%">
</picture>

Try inserting `7` at index 2 in `[3, 5, 8, 9, 12]`. How many elements need to move? CodeTrail grades the steps separately. In the example below, the final list is right, but counting all five elements costs three points.

[Open CodeTrail](https://sirizhao.github.io/code-trail/?lang=en) · [Try the insertion problem](https://sirizhao.github.io/code-trail/?lang=en#/exams/dsa?task=pen-dsa-insert) · [Illustrated guides](https://sirizhao.github.io/code-trail/guides/en/) · [Project repository](https://github.com/SiriZhao/code-trail)

<details>
<summary>See the 7/10 solution and how the printable exams work</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-written-en-dark.png">
  <img src="assets/projects/codetrail-written-en-light.png" alt="The first move earns three points and the final list earns four. The answer gives the length of the list instead of the three values that shift." width="100%">
</picture>

The list has five elements, but the first two stay put. Moving 12, 9 and 8 in that order makes room for 7.

Scan the QR code on a printed A4 paper to open the same exam in the same language. The browser saves drafts for each exam separately and adds missed questions to your review list.

</details>

<details>
<summary>Trace a shortest path, then run a Python project</summary>

In the [shortest path lesson](https://sirizhao.github.io/code-trail/?lang=en#/courses/dsa-17), the direct route costs 9. Going via node 2 costs 1 + 2. Python records the algorithm’s state as it runs. Drag the slider to see when the distance drops to 3, or change the weights and run a new trace.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-en-dark.png">
  <img src="assets/projects/codetrail-en-light.png" alt="Step 5 of the shortest path trace updates the cost of reaching node 1 from 9 to 3." width="100%">
</picture>

- **Practice.** Twelve study plans link lessons to practice problems. The editor points to the first character where the outputs differ.
- **Execution.** React 19, TypeScript and Vite load the editor and language runtimes on demand. Eight languages run directly in the browser. Web Workers run C via xcc-wasm and Python via a WebAssembly build of CPython.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-project-en-dark.png">
  <img src="assets/projects/codetrail-project-en-light.png" alt="A Python script formats a name badge. Six test cases run beside the editor." width="100%">
</picture>

[Make a name badge](https://sirizhao.github.io/code-trail/?lang=en#/practice/project-python-badge) · [Try “Cheapest fare”](https://sirizhao.github.io/code-trail/?lang=en#/practice/dsa-dijkstra) · [Exam catalog](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md) · [Workbook (PDF)](https://sirizhao.github.io/code-trail/worksheets/en.pdf) · [Download v2.2.0](https://github.com/SiriZhao/code-trail/releases/tag/v2.2.0)

</details>

### 04 · Alpha Mosaic

**A workspace for AI agents to test investment ideas** · `v0.8.0`

How much of a strategy’s lead came from one stock? I replayed **2015–2025** with NVIDIA in the selection pool, then ran the same rule with NVIDIA excluded from direct picks. The benchmark stayed the same. The strategy went from **0.56 percentage points ahead** of the S&P 500 Total Return Index per year to **0.28 points behind**.

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/projects/alpha-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-dark.svg">
  <img src="assets/projects/alpha-architecture-light.svg" alt="Six Agent Skills use three MCP servers with 10 research tools, 4 evidence tools and 14 experiment tools. Excluding NVIDIA shifts annualized performance relative to the index from +0.56 to −0.28 percentage points." width="100%">
</picture>

**Six Agent Skills** guide the work. One agent can run a study, another can check the data and costs behind it, and a third can try a different assumption. Three local MCP servers give them **28 tools** to do that.

[Explore the backtest](https://sirizhao.github.io/alpha-mosaic/#stress) · [Methods and results](https://github.com/SiriZhao/alpha-mosaic/blob/main/docs/reference/nvda-stress.md) · [Source](https://github.com/SiriZhao/alpha-mosaic) · [Download v0.8.0](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.8.0)

<details>
<summary>How agents reproduce a study</summary>

- **Research.** Codex, Claude Code and OpenCode can launch a job and pass its `run_id` to another agent. The CLI and MCP servers use the same `ApplicationService` to calculate positions, trades and costs.
- **Evidence.** A reviewer can compare the input fingerprints, cutoff dates, code versions and cost assumptions of two runs. The NVIDIA experiment spans 2,766 trading days and models costs of 15 basis points per side.
- **Experiments.** An agent registers a dataset, saves a plan and runs it in a local queue. The resulting report ties the numbers back to the plan.

[Agent workflows and MCP tools](https://github.com/SiriZhao/alpha-mosaic/blob/v0.8.0/docs/agent-suite.md)

</details>

### 05 · RecallForge Skill

**An interactive tutor built with Agent Skills** · `v3.0.0` · `Cross-platform compatibility validated`

I can follow a worked example and still struggle with a new problem the next morning. I built RecallForge Skill to bring those tricky steps back into practice. It maps out a course, teaches one topic at a time and asks original questions that prompt active recall.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/recallforge-loop-dark.svg">
  <img src="assets/projects/recallforge-loop-light.svg" alt="A topic map guides lessons, active recall, scored feedback and rolling retests. The saved state carries progress into the next session." width="100%">
</picture>

In a [biology lesson on photosynthesis](https://github.com/SiriZhao/recallforge-skill/blob/main/evaluation/scenarios/biology-01.json), the tutor explains how the two stages differ, poses a new question and waits for an answer. It can give partial credit, point to the first misstep and revisit that concept in a later session.

<details>
<summary>Learning state, host integration and evaluation methods</summary>

- Host adapters translate responses from native controls or text into a common set of learning events. A JSON Schema defines progress snapshots. Event replay checks scoring and session recovery.
- Learners set their own pace. A saved snapshot carries their mistakes, progress and review schedule into a new session. Teaching rules can vary by subject while the scoring and review cycle stays consistent.
- I adapted the tutor for multiple models and evaluated its teaching across **12 original scenarios and 15 criteria**. The evaluation covers scoring, session recovery, explanations and exercise design.

[Learning state schema](https://github.com/SiriZhao/recallforge-skill/blob/main/schemas/learning_state.schema.json) · [System architecture](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/architecture.md)

</details>

[Download](https://github.com/SiriZhao/recallforge-skill/releases/tag/v3.0.0) · [Source](https://github.com/SiriZhao/recallforge-skill) · [Evaluation methods](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/teaching-evaluation.md)

## Technical toolkit

| Area | Tools and examples |
| --- | --- |
| **Code** | `Python` `C` `JavaScript` `TypeScript` `SQL`<br>I use Python to record algorithm traces and compare solutions across languages in CodeTrail. |
| **AI apps** | `LLM APIs` `llama.cpp` `GGUF`<br>I run writing prompts in CleanText with local and cloud models and compare the edits with the original. |
| **Agents** | `Agent Skills` `MCP` `Pydantic` `JSON Schema` `SQLite`<br>Agents share a research snapshot in Alpha Mosaic. RecallForge saves a learner’s progress between sessions. |
| **Vision** | `OpenCV` `YOLO` `Kalman` `IMM` `IDF1`<br>I replay close encounters and measure both identity continuity and forecast error. |
| **Edge** | `K230` `CanMV` `Jetson Orin NX` `ARM64 Linux` `NVDEC` `TensorRT` `CUDA Graphs`<br>I trace two video streams from capture through hardware decoding and detection. |
| **Robotics** | `ROS 2 Jazzy` `DDS` `Gazebo Harmonic` `EKF` `SLAM Toolbox` `Nav2` `AMCL`<br>I test message timing in replay. Our team studies localization and crop-row navigation in simulation. |
| **Systems** | `React 19` `Vite` `Tauri 2` `Rust` `FastAPI` `Web Workers` `WebAssembly`<br>I compile one Rust parser for both the desktop and browser editions of CleanText. |
| **Docs** | `Markdown AST` `OOXML` `DOCX` `OMML` `LaTeX` `OCR`<br>I preserve table structure and editable equations when moving notes between Markdown and Word. |
| **Data** | `NumPy` `pandas` `OpenBB` `QuantStats` `PyPortfolioOpt`<br>I align 10-K filings with market prices by filing date and compare turnover, drawdowns and returns. |
| **Code protection** | `JavaScript` `SHA-256`<br>CodeTrail’s release build shortens internal JavaScript identifiers and checks that grading stays consistent. I publish checksums for downloads and I’m exploring code encryption and key management for offline apps. |
| **DevOps** | `Git` `GitHub Actions` `Docker` `pytest` `Vitest` `Playwright` `Ruff` `Pyright`<br>I use shell scripts and PowerShell to automate regression tests, browser checks and cross-platform builds. |

## Areas of interest

#### Software I want to build

- **Applied AI.** Writing tools that let me compare a suggested edit with my draft and keep the parts I like.
- **AI agents and multi-agent systems.** Ways for agents to share evidence while pursuing different explanations.
- **Software systems and algorithm engineering.** Taking an algorithm from a notebook to a repeatable experiment and then to a device.

#### Questions I’m working on

- **Computer vision and perception.** When an object disappears behind a leaf, how can the tracker recognize it as it comes back into view?
- **Embedded systems and edge AI.** What should run on the camera, and what can wait for the host computer?
- **Robotics and intelligent machines.** How can I line up the moment a camera sees a change with the moment the chassis responds?

#### Where I’d like to take this work

- **Intelligent driving and autonomous systems.** I want to study how a vehicle combines sensor readings to anticipate the paths of nearby road users.
- **Smart and precision agriculture.** I’m interested in how a robot can plan a route between crop rows that gives its cameras a better view of the plants.
- **Intelligent manufacturing and industrial automation.** I’d like to explore how visual inspection can guide adjustments on a production line.

## Learning and engineering

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/learning-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/learning-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/learning-dark.svg">
  <img src="assets/profile/learning-light.svg" alt="Explore, learn, design, experiment, build, validate and iterate" width="100%">
</picture>

One of my test documents is a single paragraph with a fraction in it. I import it from Word, export it again and try to edit the numerator. That tiny example gives me a reason to read the file format specification and a regression test I can keep.

I write down what the software should do before I build it. I use AI tools to find references, compare designs and think of test cases. For experiments, I keep the data and evaluation method together. For open-source releases, I include examples that others can run and change.

## Other projects

- [**RecallForge AI**](https://github.com/SiriZhao/recallforge-ai) · Turn PDFs, slides and scans into practice exams and Anki cards. Each excerpt links back to its page or slide. [v0.6.0](https://github.com/SiriZhao/recallforge-ai/releases/tag/v0.6.0)
- [**Meridian Alpha**](https://github.com/SiriZhao/meridian-alpha) · A portfolio simulator with a SQLite ledger. I can return to an earlier decision and review the market data and risk checks behind it.

## Open source contributions

**CC Switch · Qwen Token Plan** · [PR #11056](https://github.com/farion1231/cc-switch/pull/11056)

I use CC Switch to manage several AI providers. Every time I wanted to check my Qwen allowance, I had to open a separate dashboard. I picked up a [community request](https://github.com/farion1231/cc-switch/issues/7484) to put the remaining quota and reset countdown on the provider card. The card and system tray now share a single quota query.

What if you switch from key A to B and back to A before the first request finishes? I gave each change a revision number so the card can tell the two replies for A apart and show the latest one.

## Collaboration

I’m interested in research collaborations and internships in applied AI, software systems, computer vision, embedded computing and robotics. If you use one of my projects, I’d love to hear what you tried and what you’d change.

## GitHub contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
  <img src="assets/generated/activity-light.svg" alt="A blue snake collects teal squares across my GitHub contribution calendar for the past year" width="100%">
</picture>

[Explore my repositories](https://github.com/SiriZhao?tab=repositories)

## Connect

<p align="center">Working on a similar problem? I’d love to compare notes.</p>
<p align="center"><a href="https://github.com/SiriZhao">@SiriZhao</a> · <a href="https://github.com/SiriZhao/CleanText-Studio/discussions">CleanText discussions</a> · <a href="#user-content-about-me">Back to top ↑</a></p>
