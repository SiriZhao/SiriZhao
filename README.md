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

<p align="center"><a href="#user-content-featured-projects">Projects</a>&nbsp;·&nbsp;<a href="#user-content-02--pestmotion">Research</a>&nbsp;·&nbsp;<a href="#user-content-technical-toolkit">Toolkit</a>&nbsp;·&nbsp;<a href="#user-content-open-source-contributions">Open source</a>&nbsp;·&nbsp;<a href="#user-content-areas-of-interest">Interests</a>&nbsp;·&nbsp;<a href="#user-content-connect">Contact</a></p>

## About me

I'm **Siri Zhao**, an undergraduate at **Nanjing Agricultural University** (2025 cohort). I major in **Agronomy** and minor in **Computer Science and Technology**.

I build tools I wish I had in class. **CleanText Studio** lets me keep editing the equations in my lab notes after I export them to Word. In **CodeTrail**, I can change the input to an algorithm and see exactly which step takes a different turn.

My undergraduate research brings together **computer vision, embedded computing and robotics**. In **PestMotion**, I study how a robot can predict where a target will be by the time it can respond. I’m also interested in how AI agents can test competing ideas against the same evidence.

## Featured projects

01 [**CleanText Studio**](#user-content-01--cleantext-studio) · Documents · v3.5.0<br>
02 [**PestMotion**](#user-content-02--pestmotion) · Motion prediction<br>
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

Live detections and recordings now go through the same tracker and predictors. I can replay a turn, line up each forecast with the observation that came in later and see how far ahead a constant-velocity model holds up against an interacting multiple model (IMM) estimator.

<details>
<summary>Tracking identities, selecting models and calibrating predictions</summary>

- **Keeping track of identities.** I use Mahalanobis distance to narrow down the plausible matches, then assign detections across all tracks at once. When an object reappears, I can check whether it kept its original ID.
- **Motion models.** I compare constant velocity (CV), constant acceleration (CA) and a simplified turning model (CTRV-lite). The IMM estimator blends these motion hypotheses. An adaptive selector switches predictors as motion changes.
- **Shadow evaluation.** Several predictors run side by side on the same observations. As new frames arrive, I compare each prediction with the position observed at that time and check how often the target falls inside the predicted interval.
- **Multi-scale prediction.** I align irregular observations by timestamp. For each track and prediction horizon, recent errors determine the weight of each time scale. I compare the result with the constant-velocity baseline.
- **Next experiment.** I plan to vary turn rate and transmission delay independently to separate errors caused by the motion model from errors caused by an older frame.

</details>

#### Vision · From camera to edge computer

In Phase I, we connected a **Kendryte K230 running CanMV** to the host workbench. The host processes images with OpenCV and receives YOLO detections. On the **NVIDIA Jetson Orin NX**, I follow the same frame through capture, transmission, decoding and inference. Those timestamps help me spot where delays build up after a dropped frame or a reconnect.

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

In the robotics workbench I can trace a predicted path back to the frames that produced it. In software-in-the-loop experiments, I replay trajectories over ROS 2 and DDS, delay some updates and watch how the receiving node catches up as fresh predictions arrive.

**Team simulations.** Using ROS 2 Jazzy and Gazebo Harmonic, we combined wheel odometry and IMU readings with an extended Kalman filter. We built a map with SLAM Toolbox, reloaded it, then used AMCL to locate the robot and Nav2 to guide it back to its goal. Separate grid simulations covered A* pathfinding, crop-row inspection and replanning around moving obstacles.

**Next steps.** I want to map observations into the robot’s coordinate frame and study how a planner can use motion forecasts. Our team plans to connect the perception computer, RoboMaster C board and chassis controller, with autonomous inspection and coordination between robots in mind.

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
| **Vision** | `OpenCV` `YOLO` `Kalman` `IMM`<br>I replay the same footage to see where trackers lose an object and how prediction errors grow over time. |
| **Edge** | `K230` `CanMV` `Jetson Orin NX` `ARM64 Linux` `UART` `RTSP` `GStreamer`<br>I match detections to video frames and measure the delay through capture, transmission, decoding and inference. |
| **Robotics** | `ROS 2 Jazzy` `DDS` `Gazebo Harmonic` `EKF` `SLAM Toolbox` `Nav2` `AMCL`<br>Our team combines odometry and IMU data to study localization and navigation in simulation. |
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

A [user asked](https://github.com/farion1231/cc-switch/issues/7484) to see how much of their plan was left without leaving CC Switch. I submitted a change that puts the remaining quota, time until reset and a refresh button on the provider card.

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
