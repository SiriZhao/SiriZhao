<p align="right"><strong>English</strong> · <a href="README.zh-CN.md">简体中文</a> · <a href="https://sirizhao.github.io/">Portfolio ↗</a></p>

<div>
<a href="https://sirizhao.github.io/"><picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/hero-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/hero-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/hero-dark.svg">
  <img src="assets/profile/hero-light.svg" alt="Siri Zhao · Nanjing Agricultural University, 2025 cohort · Robotics / AI Agents / Software" width="100%">
</picture></a>
</div>

<p align="center"><strong>Undergraduate Lifelong&nbsp;learner Interdisciplinary&nbsp;explorer Open‑source&nbsp;contributor</strong></p>

<p align="center"><a href="#user-content-featured-projects">Projects</a>&nbsp;·&nbsp;<a href="#user-content-01--pestmotion">Research</a>&nbsp;·&nbsp;<a href="#user-content-technical-toolkit">Toolkit</a>&nbsp;·&nbsp;<a href="#user-content-open-source-contributions">Open&nbsp;source</a>&nbsp;·&nbsp;<a href="#user-content-areas-of-interest">Interests</a>&nbsp;·&nbsp;<a href="#user-content-get-in-touch">Contact</a></p>

## About me

I’m **Siri Zhao**, an undergraduate at **Nanjing Agricultural University** (2025 cohort). I major in **Agronomy** and minor in **Computer Science and Technology**.

I spend much of my time on **PestMotion**, a robot that patrols soybean fields on its own and uses a laser to kill insect pests. I write the software that tracks insects and predicts where they’ll move, even when they jump or slip behind a leaf.

A few of my open-source projects started in class. I wrote **CleanText Studio** so I could keep editing the equations in my lab notes after exporting them to Word. I built **CodeTrail** because I wanted to rewind a program and see exactly when a variable changed.

## Featured projects

01 [**PestMotion**](#user-content-01--pestmotion) · Soybean pest control · [Jump replay](https://sirizhao.github.io/#jump)<br>
02 [**CleanText Studio**](#user-content-02--cleantext-studio) · Document tools · v3.5.0<br>
03 [**Alpha Mosaic**](#user-content-03--alpha-mosaic) · AI agents for research · v0.8.0<br>
04 [**CodeTrail**](#user-content-04--codetrail) · Programming practice · v2.2.0<br>
05 [**RecallForge Skill**](#user-content-05--recallforge-skill) · AI tutoring · v3.0.0

### 01 · PestMotion

**Robotic pest control for soybeans · Undergraduate research**<br>Phase I on-device integration complete

Our team adapted a **RoboMaster infantry robot** for autonomous patrols and laser pest control in soybean fields. Timing matters. An insect can be sitting on a leaf when the camera captures a frame and already be in the air by the time the Jetson processes it.

<div>
<a href="https://sirizhao.github.io/#jump"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-studio-dark.png">
  <img src="assets/profile/pestmotion-studio-light.png" alt="The insect has started to fall. Three orange points predict its path. The plot shows vertical position over time." width="100%">
</picture></a>
</div>

[Watch the jump and landing · 15 s](https://sirizhao.github.io/#jump) · [Download MP4](assets/profile/pestmotion-workbench.mp4) · [Try a different forecast horizon](https://sirizhao.github.io/#research)

The blue line follows the insect. The orange dots predict its position 50, 100 and 250 milliseconds ahead. On the second pass, the video slows to quarter speed. Watch the hollow circles as the insect starts to fall. Each marks a prediction made 100 milliseconds earlier, so you can see how close it came to the actual path.

I’m responsible for the robot’s **NVIDIA Jetson Orin NX** and for **robot simulation**. On the Jetson, I bring in both camera feeds, deploy the models and develop the tracking and prediction algorithms. My teammates focus on the YOLO vision model, mechanical design and fabrication, and the RoboMaster hardware and software. I’ll be joining them on the RoboMaster work next.

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/pestmotion-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-dark.svg">
  <img src="assets/profile/pestmotion-architecture-light.svg" alt="PestMotion, a RoboMaster infantry robot adapted for autonomous patrols and laser pest control in soybean fields. The diagram shows dual-camera vision, motion prediction and robot simulation." width="100%">
</picture>

#### Algorithm · Tracking an insect through a turn

Two insects disappear behind a leaf. When one emerges on each side, did they pass each other or turn back? [Both paths fit the same observations.](https://sirizhao.github.io/#identity)

In simulation, I vary the distance between the tracks, the sampling rate and the jitter in the detections. I use IDF1 to measure how well the tracker keeps the identities straight. When the IDs swap, I step back a few frames to find the first mismatch.

<details>
<summary>How I match detections and compare forecasts</summary>

- I use Mahalanobis distance to rule out unlikely matches, solve the assignment across all tracks, then update position and velocity with a Kalman filter.
- I compare constant velocity (CV), constant acceleration (CA) and a simplified turn model (CTRV-lite). An interacting multiple model (IMM) filter blends their estimates. A separate selector can switch predictors as the target’s motion changes.
- A short track history picks up a turn quickly. A longer one smooths out jitter. My multiscale predictor weights the two using recent errors for each target and forecast horizon.
- I run several predictors on the same observations in parallel. For each one, I measure position error and count how often the observed position falls inside the predicted interval.

</details>

#### Vision · Two cameras on one Jetson

The full frame tells us where to look on the plant. A close crop makes a tiny insect easier to spot. During on-device testing, a K230 sent two 1080p feeds to the Jetson. I run inference on each frame and its crop together, merge duplicate boxes, then update the tracks for that camera.

<details>
<summary>From the camera to the replay window</summary>

- The Kendryte K230 runs CanMV and sends H.264 video over USB. The host can also read detections over UART and take network video over TCP or RTSP.
- On the Jetson, I use NVDEC to decode both streams and TensorRT with CUDA Graphs to run the team’s YOLO model.
- The Windows workbench plays both recordings side by side. I match the video frames to their JSONL records by timestamp, inspect the boxes in OpenCV and measure time spent on capture, transport, decoding and inference.

</details>

#### Robotics · Testing a route between crop rows

I built the simulation in Gazebo. I fuse wheel odometry and IMU readings with an extended Kalman filter, build the map with SLAM Toolbox, localize with AMCL and use Nav2 to revisit a goal. On a separate grid map, I use A* to test how the route changes when a moving obstacle blocks a row.

[Block a lane on the sample map](https://sirizhao.github.io/#route) and see how many extra steps the robot takes to reach the same spot.

If a prediction looks 100 milliseconds ahead and reaches the planner after 60 milliseconds, the robot has 40 milliseconds left to act. I replay two simulated streams over ROS 2 and DDS, pause one receiver, then check which messages reach it when it resumes.

Next I’ll map image coordinates to the robot’s frame and work with my teammates on the RoboMaster C board and chassis controls. I’d like to test how far the robot needs to move sideways to see a target again after a leaf blocks the camera.

### 02 · CleanText Studio

**Document conversion and AI-assisted writing** · `v3.5.0 stable`

I take lab notes in Markdown and hand in reports as Word files. I used to spend time rebuilding tables and retyping equations. CleanText can restore a missing table separator and export a fraction I can still edit in Word.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-35-conversion-dark.png">
  <img src="assets/projects/cleantext-35-conversion-light.png" alt="CleanText converts a Markdown lab note to DOCX. The preview shows a table and a leaf area of 8 cm²." width="100%">
</picture>

The desktop and web apps convert Markdown, TXT and DOCX locally. I can queue up to 100 files, keep a separate draft for each one and save editing instructions in Prompt Studio. The desktop app runs local models through llama.cpp and connects to cloud AI services.

[Download for Windows, macOS or Linux](https://github.com/SiriZhao/CleanText-Studio/releases/tag/v3.5.0) · [Open the web app](https://sirizhao.github.io/CleanText-Studio/) · [Source](https://github.com/SiriZhao/CleanText-Studio)

<details>
<summary>Desktop, web, WeChat and Anna Edition</summary>

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/projects/cleantext-ecosystem-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/projects/cleantext-ecosystem-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-ecosystem-dark.svg">
  <img src="assets/projects/cleantext-ecosystem-light.svg" alt="Desktop and web apps, the JingWen WeChat mini program and Anna Edition." width="100%">
</picture>

- **JingWen v2.0.0**, the WeChat mini program, keeps a local history and exports Word files. [WeChat code](assets/projects/cleantext-wechat-code.webp) · [Features](assets/projects/cleantext-wechat-features.webp) · [Version](assets/projects/cleantext-wechat-about.webp)
- **Anna Edition** uses Executa for file and model access. It imports, edits and exports DOCX files. I’ve submitted it for store review.

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/projects/cleantext-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/projects/cleantext-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-architecture-dark.svg">
  <img src="assets/projects/cleantext-architecture-light.svg" alt="Desktop and browser share a Rust parser through a native library and WebAssembly." width="100%">
</picture>

Desktop and web share a React 19 interface in 12 languages. On desktop, Tauri 2 sends jobs over JSON Lines to a Python sidecar that calls a native Rust library. In the browser, a Web Worker runs the same Rust table parser compiled to WebAssembly.

The engine maps Markdown syntax trees and Word’s OMML equations into a common document model. I also expose it through the `cts` command line and the `cts-mcp` server. For [v3.5.1](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/release/v3.5.1.en.md), I’m working on keeping measurements like 8 cm² in the sentence where they belong.

[Document engine](https://github.com/SiriZhao/CleanText-Studio/blob/v3.5.0/docs/architecture/structure-core.md) · [CLI and MCP](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/AUTOMATION.md) · [Rust source](https://github.com/SiriZhao/CleanText-Studio/blob/v3.5.0/engine/src/lib.rs)

</details>

### 03 · Alpha Mosaic

**AI agents for quantitative research** · `v0.8.0`

I wanted to know how much of a strategy’s lead over the index came from a single stock. I ran the same backtest twice over 2015–2025. On the second run, I took NVIDIA out of the selection pool and left the benchmark unchanged.

The strategy went from **0.56 percentage points ahead** of the S&P 500 Total Return Index to **0.28 points behind** it, measured by annualized net return.

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/projects/alpha-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-dark.svg">
  <img src="assets/projects/alpha-architecture-light.svg" alt="Six skills, three MCP servers and 28 tools. The difference in annualized returns versus the index changes from +0.56 to −0.28 percentage points when NVIDIA is excluded." width="100%">
</picture>

I built Alpha Mosaic so several AI agents could work on the same experiment. One runs the backtest, another checks the data and costs, and a third can test a different explanation. They can pick up each other’s work using a single run ID.

[Explore the backtest](https://sirizhao.github.io/alpha-mosaic/#stress) · [Methods and results](https://github.com/SiriZhao/alpha-mosaic/blob/main/docs/reference/nvda-stress.md) · [Source](https://github.com/SiriZhao/alpha-mosaic) · [Download v0.8.0](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.8.0)

<details>
<summary>Reproducing the comparison</summary>

- Both runs cover 2,766 trading days and assume 15 basis points of trading costs per side.
- Six Agent Skills guide the work. Three local MCP servers provide 28 tools. The CLI and the MCP servers use the same `ApplicationService` to calculate positions, trades and fees.
- In Codex, Claude Code or OpenCode, a `run_id` leads back to the data, cutoff date, code version and cost assumptions. I can edit the experiment plan and queue another run locally.

[Agent workflows and MCP tools](https://github.com/SiriZhao/alpha-mosaic/blob/v0.8.0/docs/agent-suite.md)

</details>

### 04 · CodeTrail

**A bilingual programming workspace in the browser** · `v2.2.0`

When I’m learning an algorithm, I like to change one input and replay the program. CodeTrail puts the code, output and intermediate values side by side. For written exercises it shows where you earned or lost points.

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/projects/codetrail-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/projects/codetrail-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-dark.svg">
  <img src="assets/projects/codetrail-light.svg" alt="Insert 7 between 5 and 8 by moving 12, 9 and 8 one place to the right." width="100%">
</picture>

To insert 7 between 5 and 8, move 12, 9 and 8 one place to the right, in that order. You can get the final array right and still lose three points for writing down the length of the list instead of the number of moves.

[Open CodeTrail](https://sirizhao.github.io/code-trail/?lang=en) · [Try the insertion problem](https://sirizhao.github.io/code-trail/?lang=en#/exams/dsa?task=pen-dsa-insert) · [Illustrated guides](https://sirizhao.github.io/code-trail/guides/en/) · [Project repository](https://github.com/SiriZhao/code-trail)

<details>
<summary>See how a 7 out of 10 answer is graded</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-written-en-dark.png">
  <img src="assets/projects/codetrail-written-en-light.png" alt="A 7 out of 10 answer. The student counted five entries instead of three moves." width="100%">
</picture>

CodeTrail has 41 subjects, 944 lessons, 3,064 exercises and 166 mock exams. Each language has 18 illustrated guides and a printable workbook. Scan the QR code on a paper exam to reopen the same questions in the same language. Each exam keeps its own draft and adds missed questions to a review list.

</details>

<details>
<summary>Step through a shortest path or make a name badge in Python</summary>

In the [shortest path lesson](https://sirizhao.github.io/code-trail/?lang=en#/courses/dsa-17), the direct route from 0 to 1 costs 9. Going through node 2 costs 1 + 2. Drag the slider to find the line that changes the distance from 9 to 3.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-en-dark.png">
  <img src="assets/projects/codetrail-en-light.png" alt="At step 5, the cost of reaching node 1 falls from 9 to 3 via node 2." width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-project-en-dark.png">
  <img src="assets/projects/codetrail-project-en-light.png" alt="A Python program prints a name badge. Six test results appear beside the editor." width="100%">
</picture>

I built the workspace with React 19, TypeScript and Vite. Twelve study plans pair lessons with exercises. Eight languages run in the browser, including C via xcc-wasm and Python via CPython compiled to WebAssembly. Programs run in Web Workers. When the output differs from the expected result, the editor highlights the first mismatch.

[Make a name badge](https://sirizhao.github.io/code-trail/?lang=en#/practice/project-python-badge) · [Try “Cheapest fare”](https://sirizhao.github.io/code-trail/?lang=en#/practice/dsa-dijkstra) · [Exam catalog](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md) · [Workbook (PDF)](https://sirizhao.github.io/code-trail/worksheets/en.pdf) · [Download v2.2.0](https://github.com/SiriZhao/code-trail/releases/tag/v2.2.0)

</details>

### 05 · RecallForge Skill

**An AI tutor for practice and review** · `v3.0.0` · `Cross-platform compatibility validated`

I can follow every step of a worked example and still draw a blank when I close the book. I built RecallForge to give me a chance to work through a new problem before it explains the answer.

In a [lesson on photosynthesis](https://github.com/SiriZhao/recallforge-skill/blob/main/evaluation/scenarios/biology-01.json), it maps out the topics in my notes, explains the two stages and poses an original question. It grades my answer step by step. A few lessons later, the same concept comes back in a different question.

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/projects/recallforge-loop-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/projects/recallforge-loop-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/recallforge-loop-dark.svg">
  <img src="assets/projects/recallforge-loop-light.svg" alt="Read, recall, review the mistake and try a new question a few days later." width="100%">
</picture>

<details>
<summary>Picking up a lesson on another platform</summary>

I use Agent Skills to organize lessons, active recall and spaced review. The tutor records a typed answer and a button selection in the same format. A JSON Schema defines progress, mistakes and the review schedule, so I can resume in another session and adapt the pace to each subject.

I adapted the tutor to multiple models and evaluated it across 12 original scenarios and 15 criteria, including explanations, question design, partial credit and continuity across sessions.

[Learning state schema](https://github.com/SiriZhao/recallforge-skill/blob/main/schemas/learning_state.schema.json) · [System architecture](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/architecture.md)

</details>

[Download](https://github.com/SiriZhao/recallforge-skill/releases/tag/v3.0.0) · [Source](https://github.com/SiriZhao/recallforge-skill) · [Evaluation methods](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/teaching-evaluation.md)

## Technical toolkit

| Area | How I use it |
| --- | --- |
| **Tracking** | `OpenCV` `YOLO` `Kalman` `IMM` `IDF1`<br>I replay crossings to spot identity swaps and measure how far each forecast lands from the observed position. |
| **Edge AI** | `K230` `CanMV` `Jetson Orin NX` `ARM64 Linux` `NVDEC` `TensorRT` `CUDA Graphs`<br>I bring two camera feeds into the Jetson and time decoding and inference separately. |
| **Robotics** | `ROS 2 Jazzy` `DDS` `Gazebo Harmonic` `EKF` `SLAM Toolbox` `Nav2` `AMCL`<br>I map a simulated field in Gazebo, localize the robot and test how it gets around obstacles between crop rows. |
| **Programming** | `Python` `C` `JavaScript` `TypeScript` `SQL`<br>I record each step of an algorithm in CodeTrail so students can compare implementations. |
| **AI agents** | `Agent Skills` `MCP` `Pydantic` `JSON Schema` `SQLite`<br>Agents can pick up an existing backtest in Alpha Mosaic or resume a lesson in RecallForge. |
| **Applied AI** | `LLM APIs` `llama.cpp` `GGUF`<br>In CleanText, I compare edits from local and cloud models against the original text. |
| **Software** | `React 19` `Vite` `Tauri 2` `Rust` `FastAPI` `Web Workers` `WebAssembly`<br>I compile one Rust parser for a desktop app and a browser worker. |
| **Documents** | `Markdown AST` `OOXML` `DOCX` `OMML` `LaTeX` `OCR`<br>I convert lab notes to Word while keeping tables and equations editable. |
| **Data analysis** | `NumPy` `pandas` `OpenBB` `QuantStats` `PyPortfolioOpt`<br>I match 10-K filings to market data by publication date and compare turnover, drawdowns and returns. |
| **Code protection** | `JavaScript` `SHA-256`<br>I check that CodeTrail grades answers the same way after its build renames internal identifiers. I publish download checksums and study code encryption and key management for offline apps. |
| **Testing** | `Git` `GitHub Actions` `Docker` `pytest` `Vitest` `Playwright` `Ruff` `Pyright`<br>I use shell and PowerShell scripts to run regression tests, check browser interactions and package releases across platforms. |

## Areas of interest

#### In the lab

- **Computer vision and perception** · Reconnecting a track after a target disappears from view.
- **Embedded systems and edge AI** · Deciding what to run on the camera and what to send to the Jetson.
- **Robotics and intelligent machines** · Timing the steps between a camera exposure and the first movement of the chassis.
- **Smart and precision agriculture** · How can a robot spot pests early as the soybean canopy grows denser?

#### In my software projects

- **Applied AI** · Finding the right moment for an assistant to step in while I write or study.
- **AI agents and multi-agent systems** · Testing competing explanations against the same data.
- **Software systems and algorithm engineering** · Measuring speed, memory use and prediction error when I move an algorithm onto a device.

#### Where I’d like to take this work

- **Intelligent driving and autonomous systems** · I’d like to learn how vehicles combine camera and sensor data to predict the motion of pedestrians and other vehicles.
- **Smart manufacturing and industrial automation** · I’m interested in how machines adjust their actions in response to visual inspections on a production line.

## How I work

One of my favorite tests for CleanText is a document with a single fraction. I export it to Word, open the file and change the numerator. A screenshot of the equation can look perfect and still fail that test.

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/learning-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/learning-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/learning-dark.svg">
  <img src="assets/profile/learning-light.svg" alt="Write a fraction, export to Word, edit the numerator and save the test case." width="100%">
</picture>

I start with a small example like this and write down what should happen. I read the relevant specifications and use AI to compare approaches and suggest test cases. I put examples and instructions in the repository so I can rerun them after a change and others can try them with their own data.

## Other projects

- [**RecallForge AI**](https://github.com/SiriZhao/recallforge-ai) · Make practice exams and Anki cards from PDFs, slides and scans. Each excerpt links back to the source page or slide. [v0.6.0](https://github.com/SiriZhao/recallforge-ai/releases/tag/v0.6.0)
- [**Meridian Alpha**](https://github.com/SiriZhao/meridian-alpha) · A SQLite ledger records simulated trades alongside the market data and risk checks that informed each decision.

## Open source contributions

**CC Switch · Qwen Token Plan** · [PR #11056](https://github.com/farion1231/cc-switch/pull/11056)

I used to open a separate dashboard to see how much of my Qwen plan I had left. [Other CC Switch users wanted a shortcut too.](https://github.com/farion1231/cc-switch/issues/7484) My patch puts the balance and reset countdown on the provider card. The card and the system tray share one request.

One detail took some care. If you switch keys twice in quick succession, the first reply can arrive last. I number each switch so an old reply can’t overwrite the current balance.

## GitHub contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
  <img src="assets/generated/activity-light.svg" alt="A snake follows my GitHub contribution calendar over the past year." width="100%">
</picture>

[Explore my repositories](https://github.com/SiriZhao?tab=repositories)

## Get in touch

I’m looking for research collaborations and internships in **embodied AI, autonomous driving and AI agent development**. I’d be especially interested in work on robot perception and control, motion forecasting, deploying models on edge devices or getting several agents to tackle a problem together.

If you’re working on robot simulation, crop protection or tools for AI agents, I’d love to hear what you’re trying to figure out. My contact details are in my [résumé](https://sirizhao.github.io/#resume).

<p align="center"><a href="https://github.com/SiriZhao">@SiriZhao</a> · <a href="https://github.com/SiriZhao/CleanText-Studio/discussions">CleanText discussions</a> · <a href="#user-content-about-me">Back to top ↑</a></p>
