<p align="right"><a href="README.md">简体中文</a> · <strong>English</strong></p>

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/hero-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/hero-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/hero-dark.svg">
  <img src="assets/profile/hero-light.svg" alt="Siri Zhao · Nanjing Agricultural University, 2025 cohort · Applied AI, software and robotics" width="100%">
</picture>

<p align="center"><strong>Undergraduate · Lifelong&nbsp;learner · Interdisciplinary&nbsp;explorer · Open‑source&nbsp;contributor</strong></p>

<p align="center"><a href="#about-me">About</a> · <a href="#areas-of-interest">Focus</a> · <a href="#featured-projects">Projects</a> · <a href="#technical-toolkit">Tools</a> · <a href="#learning-and-engineering">Study</a> · <a href="#connect">Contact</a></p>

## About me

I'm **Siri Zhao**, an undergraduate at **Nanjing Agricultural University** (2025 cohort). I major in **Agronomy** and minor in **Computer Science and Technology**.

When I watch footage from a field, I often find myself following a tiny moving speck. When it stops and starts again, how does a robot know it's following the same object? And how much can the last few frames tell us about a sudden turn?

Questions like these drew me from agronomy into computer vision and motion prediction. I also build open-source tools for things I keep doing as a student, from cleaning up notes full of equations to running a C program in a browser.

## Areas of interest

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/interests-dark.svg">
  <img src="assets/profile/interests-light.svg" alt="Applied AI and multi-agent systems, computer vision and edge AI, smart agriculture and autonomous robots" width="100%">
</picture>

- I build **software and applied AI tools** for writing and learning, from document processing algorithms to interactive exercises. I'm also exploring how teams of AI agents divide up research and share evidence.
- My **research in smart and precision agriculture** looks at how embedded cameras and edge computers can help agricultural robots track motion over time.
- Next, I want to learn how **intelligent driving and autonomous systems** respond to changing surroundings, and how robots fit into smart manufacturing and industrial automation.

## Featured projects

01 [**CleanText Studio**](#01--cleantext-studio) Document workspace · v3.0.0 stable<br>
02 [**PestMotion**](#02--pestmotion) Agricultural robotics · Phase I on-device integration complete<br>
03 [**Alpha Mosaic**](#03--alpha-mosaic) Multi-agent research · v0.3.0-rc1 prerelease<br>
04 [**RecallForge Skill**](#04--recallforge-skill) Interactive learning · v3.0.0 released · Cross-platform compatibility validated<br>
05 [**C·Path**](#05--cpath) Browser-based C practice · Live on GitHub Pages

### 01 · CleanText Studio

**A local-first workspace for text and documents** · `v3.0.0 stable`

Copying lecture notes from a PDF or a web page often leaves me fixing line breaks, list indentation and equations. CleanText recognizes document structure and puts a preview beside the source. It converts between Markdown, TXT and DOCX. The desktop app can also export recognized equations as editable Word equations.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-v3-cleanup-dark.png">
  <img src="assets/projects/cleantext-v3-cleanup-light.png" alt="CleanText Studio v3.0.0 running in a browser with a Markdown field notebook and a rendered leaf area equation" width="100%">
</picture>

I save instructions I use often in **Prompt Studio** and reuse them in **AI Writing**. The desktop app runs local GGUF models through llama.cpp and can connect to a cloud AI provider of my choice.

[Download for Windows, macOS or Linux](https://github.com/SiriZhao/CleanText-Studio/releases/tag/v3.0.0) · [Open the web app](https://sirizhao.github.io/CleanText-Studio/) · [Source](https://github.com/SiriZhao/CleanText-Studio)

<details>
<summary>Four editions and the desktop architecture</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-ecosystem-dark.svg">
  <img src="assets/projects/cleantext-ecosystem-light.svg" alt="The CleanText family includes Desktop, Web, the JingWen WeChat Mini Program and Anna Edition" width="100%">
</picture>

- **Desktop and Web** share a React 19 interface. On desktop, a Rust host in Tauri 2 talks to a Python sidecar over JSON Lines. In the browser, TypeScript workers handle cleanup and conversion.
- **JingWen (净文) v2.0.0** brings text cleanup, local history and Word export to a WeChat Mini Program. [WeChat code](assets/projects/cleantext-wechat-code.webp) · [Features](assets/projects/cleantext-wechat-features.webp)
- **Anna Edition** uses Executa to connect to Anna's file and model services for DOCX import, restructuring and export. I submitted this edition for marketplace review.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-architecture-dark.svg">
  <img src="assets/projects/cleantext-architecture-light.svg" alt="React 19 and Tauri 2 connect to the Python sidecar. The engine handles document structure and connects writing tools to local models and cloud APIs." width="100%">
</picture>

[Architecture](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/ARCHITECTURE.md) · [JingWen version information](assets/projects/cleantext-wechat-about.webp)

</details>

### 02 · PestMotion

**Undergraduate research in motion perception and prediction for agricultural robots** · `Phase I on-device integration complete`

An insect can pause, crawl or turn while its detection box jitters from frame to frame. In PestMotion (PM), I study how to associate YOLO detections across frames, track multiple objects, estimate their positions and velocities, and predict where they might move next.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-studio-dark.png">
  <img src="assets/profile/pestmotion-studio-light.png" alt="PestMotion Studio replay at frame 480 with four tracked objects, motion predictions and timing measurements" width="100%">
</picture>

This replay uses a general-purpose COCO detector. The workbench synchronizes track IDs, trajectories, forecasts and latency measurements so I can step through a prediction error frame by frame.

[Watch the 12-second replay (MP4)](assets/profile/pestmotion-workbench.mp4) · `Kendryte K230 / CanMV` · `NVIDIA Jetson Orin NX`

<details>
<summary>From edge perception to planning interfaces</summary>

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/pestmotion-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-dark.svg">
  <img src="assets/profile/pestmotion-architecture-light.svg" alt="PestMotion research map. Detection frames, estimated trajectories, planning interfaces and simulated coverage." width="100%">
</picture>

- **Perception and communication** — The K230 / CanMV vision unit sends observations to the host over a serial link. I'm studying how to distribute capture, computation and replay across the vision unit and the Jetson Orin NX edge platform.
- **Motion models** — I use data association and Kalman filtering to estimate target states. On the same recorded sequence, I compare constant velocity (CV), constant acceleration (CA), turning (CTRV-lite) and interacting multiple model (IMM) predictions to evaluate adaptive model selection as motion changes.
- **Robot integration** — I'm exploring how to pass trajectories to a planner. Next, I'd like to connect image coordinates to spatial perception and study how robots can coordinate and work autonomously.

</details>

### 03 · Alpha Mosaic

**An agent-native system for data and quantitative research** · `v0.3.0-rc1 prerelease`

Where did a risk estimate in a report come from? Could I repeat the analysis on a different dataset? I built Alpha Mosaic to keep the data sources, calculations and findings from multiple agents together in a reproducible research record.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-dark.svg">
  <img src="assets/projects/alpha-architecture-light.svg" alt="Agent Skills call the application service through MCP. Structured evidence from external agents and deterministic factor and risk calculations feed a research report." width="100%">
</picture>

Agent Skills call research tools through MCP. Adapters collect structured evidence from external agents, while deterministic code computes factors and risk metrics. The case studies cover data retrieval with OpenBB, risk analysis with QuantStats and a minimum-volatility experiment with PyPortfolioOpt.

[Source](https://github.com/SiriZhao/alpha-mosaic) · [Prerelease](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.3.0-rc1) · [Architecture for this version](https://github.com/SiriZhao/alpha-mosaic/blob/v0.3.0-rc1/ARCHITECTURE.md)

### 04 · RecallForge Skill

**Cross-platform interactive learning with Agent Skills** · `v3.0.0 released` · `Cross-platform compatibility validated`

I can often follow a worked solution and then struggle to solve a similar problem the next day. That gap shaped RecallForge Skill (RFS). It maps the topics in my slides and notes, teaches one module at a time and prompts active recall with original questions.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/recallforge-loop-dark.svg">
  <img src="assets/projects/recallforge-loop-light.svg" alt="A topic map guides lessons, active recall, scored feedback and rolling retests. The saved state carries progress into the next session." width="100%">
</picture>

RFS pinpoints the first misstep, awards partial credit and revisits weak points with new questions. I can adjust the study plan to the subject and time available, then resume from a snapshot in another session. I evaluated the teaching workflow for consistent scoring, retesting and state recovery, and designed a common set of teaching rules for different models.

[Download](https://github.com/SiriZhao/recallforge-skill/releases/tag/v3.0.0) · [Source](https://github.com/SiriZhao/recallforge-skill) · [Evaluation methods](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/teaching-evaluation.md)

### 05 · C·Path

**Learn C by Doing · An interactive C workspace in the browser** · `Live on GitHub Pages`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-dark.svg">
  <img src="assets/projects/cpath-light.svg" alt="C·Path adds 13 and 29 to get 42. The workspace includes 48 original exercises and 240 local tests." width="100%">
</picture>

When I started learning C, I wanted the problem, the editor and the output in one place. C·Path lets me pick a topic, write a program, supply input and run it without installing a toolchain. Drafts, progress and practice history stay in the browser.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-practice-dark.png">
  <img src="assets/projects/cpath-practice-light.png" alt="C·Path running a two-integer sum in the browser. The editor, standard input, output of 42 and local test status are visible." width="100%">
</picture>

**48 complete original exercises and 240 local tests.** Sandrun/xcc compiles and runs C in a sandbox built with an iframe and a Web Worker. The workspace shows standard input and output, compiler diagnostics and feedback for each test.

[Start practicing](https://sirizhao.github.io/c-path/) · [Try adding two integers](https://sirizhao.github.io/c-path/#/practice/orig-sum-two-integers) · [Source](https://github.com/SiriZhao/c-path)

<details>
<summary>Learning path and interface themes</summary>

The learning path covers expressions and loops, arrays, functions and pointers. The responsive interface uses React 19, TypeScript and Vite, with light and dark themes.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-home-dark.png">
  <img src="assets/projects/cpath-home-light.png" alt="The C·Path dashboard links to the learning path, question bank and practice workspace" width="100%">
</picture>

[Light theme](assets/projects/cpath-home-light.png) · [Dark theme](assets/projects/cpath-home-dark.png)

</details>

## Technical toolkit

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/toolkit-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/toolkit-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/toolkit-dark.svg">
  <img src="assets/profile/toolkit-light.svg" alt="Programming, AI agents, computer vision, embedded and edge computing, robotics, web and desktop engineering, research data, testing and continuous integration" width="100%">
</picture>

I use Python to analyze data and replay experiments, C to study memory and execution, and TypeScript to build interfaces for algorithms and learning tools.

## Learning and engineering

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/learning-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/learning-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/learning-dark.svg">
  <img src="assets/profile/learning-light.svg" alt="Explore, learn, design, experiment, build, validate and iterate" width="100%">
</picture>

When a predicted track drifts on a turn, I go back to the frames where it happened, revisit the model's assumptions and compare algorithms on the same input. A discrepancy I can reproduce often becomes my next experiment.

For software projects, I write down the expected behavior as a specification with examples. I use AI to explore the literature, work through design choices and develop tests. Once those examples run as regression tests, I share the code alongside usage notes and experiment records.

## Other projects

- [**RecallForge AI**](https://github.com/SiriZhao/recallforge-ai) — A standalone study workspace with OCR, source tracing, active recall, mock exams and Anki export. [v0.6.0](https://github.com/SiriZhao/recallforge-ai/releases/tag/v0.6.0)
- [**Meridian Alpha**](https://github.com/SiriZhao/meridian-alpha) — A portfolio decision-support workflow combining structured research, risk checks and a SQLite simulation ledger so I can revisit the reasoning behind each step.

## Open source and collaboration

I enjoy talking through a concrete example, whether it's a document with tricky formatting or an exercise that could use a clearer explanation. Issues, documentation edits and code contributions are welcome. I'm also interested in research collaborations and internships in applied AI, robotics, embedded systems and smart agriculture.

## GitHub activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
  <img src="assets/generated/activity-light.svg" alt="The three most recently pushed public, non-fork repositories, with dates in UTC" width="100%">
</picture>

[Public repositories](https://github.com/SiriZhao?tab=repositories) · [Activity updates](https://github.com/SiriZhao/SiriZhao/actions/workflows/activity.yml)

## Connect

<p align="center">If you're curious about how machines can make sense of a changing field, I'd love to hear from you.</p>
<p align="center"><a href="https://github.com/SiriZhao">@SiriZhao</a> · <a href="https://github.com/SiriZhao/CleanText-Studio/discussions">Project discussions</a> · <a href="#about-me">Back to top ↑</a></p>
