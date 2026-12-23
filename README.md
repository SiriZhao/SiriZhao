<p align="right"><strong>English</strong> · <a href="README.zh-CN.md">简体中文</a></p>

<div>
<a href="https://sirizhao.github.io/"><picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/hero-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/hero-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/hero-dark.svg">
  <img src="assets/profile/hero-light.svg" alt="Siri Zhao · Nanjing Agricultural University, 2025 cohort · AI Agent / Robotics / Software" width="100%">
</picture></a>
</div>

<p align="center"><strong>Undergraduate Lifelong&nbsp;learner Interdisciplinary&nbsp;explorer Open‑source&nbsp;contributor</strong></p>

<p align="center"><a href="#user-content-featured-projects">Projects</a>&nbsp;·&nbsp;<a href="#user-content-02--pestmotion">Research</a>&nbsp;·&nbsp;<a href="#user-content-technical-toolkit">Toolkit</a> <a href="#user-content-areas-of-interest">Interests</a>&nbsp;·&nbsp;<a href="#user-content-connect">Contact</a></p>

## About me

I'm **Siri Zhao**, an undergraduate at **Nanjing Agricultural University** (2025 cohort). I major in **Agronomy** and minor in **Computer Science and Technology**.

Many of my projects start with a problem I run into while studying. I built **CleanText Studio** to keep the equations in my lab notes editable in Word. With **CodeTrail**, I can change the input to an algorithm and step through the result.

My undergraduate research brings together **computer vision, embedded computing and robotics**. In **PestMotion**, I study how a robot can predict where a target will be by the time it can respond. I’m also interested in how AI agents can test competing ideas against the same evidence.

## Featured projects

01 [**CleanText Studio**](#user-content-01--cleantext-studio) · Documents · v3.5.0<br>
02 [**PestMotion**](#user-content-02--pestmotion) · Motion prediction<br>
03 [**CodeTrail**](#user-content-03--codetrail) · Coding practice · v2.1.0<br>
04 [**Alpha Mosaic**](#user-content-04--alpha-mosaic) · Quant research · v0.6.0<br>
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
- **JingWen v2.0.0** supports local history and Word export. [WeChat code](assets/projects/cleantext-wechat-code.webp) · [Features](assets/projects/cleantext-wechat-features.webp) · [Version details](assets/projects/cleantext-wechat-about.webp)
- **Anna Edition** uses Executa for file and model access. It imports, restructures and exports DOCX files. The app has been submitted for store review.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-architecture-dark.svg">
  <img src="assets/projects/cleantext-architecture-light.svg" alt="The Python sidecar calls a native Rust table scanner. The Web Worker runs the same scanner compiled to WebAssembly." width="100%">
</picture>

[Document engine](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/architecture/structure-core.md) · [CLI and MCP](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/AUTOMATION.md) · [Rust source](https://github.com/SiriZhao/CleanText-Studio/blob/main/engine/src/lib.rs)

</details>

### 02 · PestMotion

**Undergraduate research in motion prediction and robotics** · `Phase I on-device integration complete`

A camera tells a robot where a target was. While the image travels from the camera to the processor, the target can turn, stop or slip out of view. In PestMotion, I study **how far ahead an agricultural robot can reliably predict motion**.

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/pestmotion-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-dark.svg">
  <img src="assets/profile/pestmotion-architecture-light.svg" alt="PestMotion estimates motion from visual detections. The team studies mapping and navigation in ROS 2 and Gazebo." width="100%">
</picture>

#### Algorithm · Tracking a moving target

I put detections from different sources on a common timeline, then match each detection to a track. A Kalman filter updates the position and velocity of each target, smoothing out small jumps in the detection boxes.

I’m especially interested in turns. I replay the same footage through a constant-velocity model and an interacting multiple model (IMM) estimator. I compare their errors as the target speeds up, turns or moves in a straight line, then repeat the comparison for longer forecasts.

<details>
<summary>Tracking identities, selecting models and calibrating predictions</summary>

- **Keeping track of identities.** I use Mahalanobis distance to narrow down the plausible matches, then assign detections across all tracks at once. When an object reappears, I can check whether it kept its original ID.
- **Motion models.** I compare constant velocity (CV), constant acceleration (CA) and a simplified turning model (CTRV-lite). The IMM estimator blends these motion hypotheses. An adaptive selector switches predictors as motion changes.
- **Shadow evaluation.** Several predictors run side by side on the same observations. As new frames arrive, I compare each prediction with the position observed at that time and check how often the target falls inside the predicted interval.
- **Multi-scale prediction.** I align irregular observations by timestamp. For each track and prediction horizon, recent errors determine the weight of each time scale. I compare the result with the constant-velocity baseline.
- **Next experiment.** I plan to vary turn rate and transmission delay independently to separate errors caused by the motion model from errors caused by an older frame.

</details>

#### Vision · From camera to edge computer

In Phase I, we connected a **Kendryte K230 running CanMV** to the host workbench. The host processes images with OpenCV and receives YOLO detections. On the **NVIDIA Jetson Orin NX**, I’m studying how much of the delay comes from image capture, transmission and inference.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-studio-dark.png">
  <img src="assets/profile/pestmotion-studio-light.png" alt="PestMotion Studio replay at frame 480 with four tracked objects, motion predictions and timing measurements" width="100%">
</picture>

[Watch the 12-second replay](assets/profile/pestmotion-workbench.mp4) · Follow four tracks alongside the predictions and timing data. This clip uses a general-purpose COCO detector.

<details>
<summary>Edge computing, data transport and performance diagnostics</summary>

- **Transport.** UART carries structured observations. USB, TCP and RTSP support different capture and streaming setups. Frame numbers, dimensions and timestamps help align detections with video. JSONL records support replay.
- **Vision experiments.** I compare full-frame and cropped detections on recorded video, merge duplicate boxes and use successive observations to confirm an object before passing its image coordinates to the tracker.
- **Deployment research.** I'm studying how to split work between on-device perception, GPU inference with CUDA and TensorRT, and host tracking under ARM64 Linux.
- **Keeping frames current.** If the camera outruns the tracker, old frames can pile up. In my Linux capture tests, a GStreamer buffer keeps the newest frame. I track the age of the frame at prediction time alongside throughput.

</details>

#### Robotics · Mapping and navigation

In the robotics workbench, I can pick a predicted trajectory and replay the frames behind it. The next question is how to turn a path in image coordinates into something a motion planner can use.

**Team simulations.** Using ROS 2 Jazzy and Gazebo Harmonic, we combined wheel odometry and IMU readings with an extended Kalman filter. We built a map with SLAM Toolbox, reloaded it, then used AMCL to locate the robot and Nav2 to guide it back to its goal. Separate grid simulations covered A* pathfinding, crop-row inspection and replanning around moving obstacles.

**Next steps.** I want to map observations into the robot’s coordinate frame and study how a planner can use motion forecasts. Our team plans to connect the perception computer, RoboMaster C board and chassis controller, with autonomous inspection and coordination between robots in mind.

### 03 · CodeTrail

**Learn programming in English or Chinese, right in the browser** · `v2.1.0`

CodeTrail lets you edit and run code, trace an algorithm or work through a problem on paper. It covers **38 languages**, HTML and CSS, and data structures and algorithms. Choose from **944 lessons and 3,064 exercises**, or take one of **166 mock exams** online or on paper.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-dark.svg">
  <img src="assets/projects/codetrail-light.svg" alt="Inserting 7 at index 2 moves 12, 9 and 8 one place to the right." width="100%">
</picture>

Try inserting `7` at index 2 in `[3, 5, 8, 9, 12]`. How many elements need to move? CodeTrail grades the steps separately. In the example below, the final list is right, but counting all five elements costs three points.

[Open CodeTrail](https://sirizhao.github.io/code-trail/?lang=en) · [Try the insertion problem](https://sirizhao.github.io/code-trail/?lang=en#/exams/dsa?task=pen-dsa-insert) · [Practice exams](https://github.com/SiriZhao/code-trail/blob/v2.1.0/docs/exams.en.md) · [Source](https://github.com/SiriZhao/code-trail)

<details>
<summary>See the 7/10 solution and how the printable exams work</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-written-en-dark.png">
  <img src="assets/projects/codetrail-written-en-light.png" alt="The first move earns three points and the final list earns four. The answer gives the length of the list instead of the three values that shift." width="100%">
</picture>

The list has five elements, but the first two stay put. Moving 12, 9 and 8 in that order makes room for 7. This is one of **552 written exercises** with step-by-step feedback.

Scan the QR code on a printed A4 paper to open the same exam in the same language. The browser saves drafts for each exam separately and adds missed questions to your review list.

</details>

<details>
<summary>Trace a shortest path, then run a Python project</summary>

In the [shortest path lesson](https://sirizhao.github.io/code-trail/?lang=en#/courses/dsa-17), the direct route costs 9. Going via node 2 costs 1 + 2. Python records the algorithm’s state as it runs. Drag the slider to see when the distance drops to 3, or change the weights and run a new trace.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-en-dark.png">
  <img src="assets/projects/codetrail-en-light.png" alt="Step 5 of the shortest path trace updates the cost of reaching node 1 from 9 to 3." width="100%">
</picture>

- **Practice.** Twelve study plans link lessons to practice problems. The 1,924 programming and SQL problems come with 14,122 input/output cases. The editor points to the first character where the outputs differ.
- **Execution.** React 19, TypeScript and Vite load the editor and language runtimes on demand. Eight languages run directly in the browser. Web Workers run C via xcc-wasm and Python via a WebAssembly build of CPython.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-project-en-dark.png">
  <img src="assets/projects/codetrail-project-en-light.png" alt="A Python script formats a name badge. Six test cases run beside the editor." width="100%">
</picture>

[Make a name badge](https://sirizhao.github.io/code-trail/?lang=en#/practice/project-python-badge) · [Try “Cheapest fare”](https://sirizhao.github.io/code-trail/?lang=en#/practice/dsa-dijkstra) · [Architecture](https://github.com/SiriZhao/code-trail/blob/v2.1.0/docs/architecture.md) · [Runtime](https://github.com/SiriZhao/code-trail/blob/v2.1.0/docs/runtime.md) · [Download v2.1.0](https://github.com/SiriZhao/code-trail/releases/tag/v2.1.0)

</details>

### 04 · Alpha Mosaic

**A quantitative research workspace for AI agents** · `v0.6.0`

If a stock slips from tenth to eleventh place, is it worth replacing? I tested a rule that lets a portfolio keep eligible holdings a little below the cutoff. Across **60 paired historical comparisons**, this rank buffer reduced turnover in all 60. In **42** comparisons, the buffer improved annualized net returns. In **20**, the strategy beat SPY more often across the test windows.

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/projects/alpha-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-dark.svg">
  <img src="assets/projects/alpha-architecture-light.svg" alt="One Agent Skill and 10 MCP tools. In 60 historical comparisons, the rank buffer lowered turnover in 60, raised annualized net returns in 42 and increased the number of wins against SPY in 20." width="100%">
</picture>

Codex, Claude Code and OpenCode share one **Agent Skill** and **10 local MCP tools**. One agent can propose a rule and another can replay it on the same data. The tools combine price trends with earnings from 10-K filings. I can also freeze a model portfolio and follow it for the next 63 trading days.

[Compare strategies](https://sirizhao.github.io/alpha-mosaic/#selection) · [Selection study](https://github.com/SiriZhao/alpha-mosaic/blob/v0.6.0/docs/reference/selection-study.md) · [Source](https://github.com/SiriZhao/alpha-mosaic) · [Download v0.6.0](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.6.0)

<details>
<summary>How agents share data and compare strategies</summary>

- **A shared engine.** The host assigns research and review tasks to different agents. The CLI and MCP call the same `ApplicationService` for data alignment, risk calculations and historical replay.
- **Paired replays.** I keep the universe, start date and costs fixed and vary the rank buffer. In a separate [slippage study](https://github.com/SiriZhao/alpha-mosaic/blob/v0.6.0/docs/research-walkthrough.md), `research_scenario` replays 502 trading days to isolate how execution prices affect returns in each window.
- **Research notes.** The agent can save a hypothesis, evidence and counterexamples with `research_note`, then retrieve them with `research_recall` to compare against new observations.

[Architecture](https://github.com/SiriZhao/alpha-mosaic/blob/v0.6.0/ARCHITECTURE.md) · [Skill](https://github.com/SiriZhao/alpha-mosaic/blob/v0.6.0/skills/alphamosaic/SKILL.md) · [Scenario implementation](https://github.com/SiriZhao/alpha-mosaic/blob/v0.6.0/src/alphamosaic/core/agent_evidence.py)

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
| **Vision** | `OpenCV` `YOLO` `Kalman` `IMM`<br>I replay the same footage to see where trackers lose an object and how prediction errors grow over time. |
| **Edge** | `K230` `CanMV` `Jetson Orin NX` `ARM64 Linux` `UART` `RTSP` `GStreamer`<br>I match detections to video frames and measure the delay from capture to inference. |
| **Robotics** | `ROS 2 Jazzy` `Gazebo Harmonic` `EKF` `SLAM Toolbox` `Nav2` `AMCL`<br>Our team combines odometry and IMU data to study localization and navigation in simulation. |
| **Systems** | `React 19` `Vite` `Tauri 2` `Rust` `FastAPI` `Web Workers` `WebAssembly`<br>I compile one Rust parser for both the desktop and browser editions of CleanText. |
| **Docs** | `Markdown AST` `OOXML` `DOCX` `OMML` `LaTeX` `OCR`<br>I preserve table structure and editable equations when moving notes between Markdown and Word. |
| **Data** | `NumPy` `pandas` `OpenBB` `QuantStats` `PyPortfolioOpt`<br>I align 10-K filings with market prices by filing date and compare turnover, drawdowns and returns. |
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

## Open source and collaboration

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
