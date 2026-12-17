<p align="right"><strong>简体中文</strong> · <a href="README.en.md">English</a></p>

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/hero-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/hero-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/hero-dark.svg">
  <img src="assets/profile/hero-light.svg" alt="Siri Zhao · 南京农业大学 2025 级本科生 · 应用 AI、软件与机器人" width="100%">
</picture>

<p align="center"><strong>本科生·持续学习者·跨学科探索者·开源贡献者</strong></p>

<p align="center"><a href="#user-content-代表项目">项目</a> · <a href="#user-content-02--pestmotion">科研</a> · <a href="#user-content-技术与工具">技术栈</a> · <a href="#user-content-探索方向">兴趣</a> · <a href="#user-content-学习与工程实践">实践</a> · <a href="#user-content-联系与交流">联系</a></p>

## 关于我

我是 **Siri Zhao**，南京农业大学 **2025 级本科生**，主修**农学**，辅修**计算机科学与技术**。

把一页笔记导出为 Word 时，公式怎样才能继续编辑？智能体改动一个实验参数，怎样看清它对结果的影响？把相机接到机器人上，从拍下画面到处理完这一帧，目标已经移动了多远？

这些问题成了我做开源项目和科研实验的起点。目前，我一边开发**应用 AI 与多智能体系统**，一边研究**计算机视觉、运动预测与嵌入式计算**，探索软件里的算法如何在真实设备上工作。

## 代表项目

01 [**CleanText Studio**](#user-content-01--cleantext-studio) · 智能文档 · v3.0.0 稳定版<br>
02 [**PestMotion**](#user-content-02--pestmotion) · 运动预测 · 一期实机联调完成<br>
03 [**Alpha Mosaic**](#user-content-03--alpha-mosaic) · 智能体量化研究 · v0.5.0<br>
04 [**RecallForge Skill**](#user-content-04--recallforge-skill) · 跨平台学习 · v3.0.0<br>
05 [**C·Path**](#user-content-05--cpath) · 12 章课程 · 200 道原创练习

### 01 · CleanText Studio

**本地优先的智能文档工作台** · `v3.0.0 稳定版`

把网页、PDF 或 AI 对话中的内容整理成一份能继续修改的文档，是我做 CleanText 的起点。它能修复断行、恢复标题与列表层级，在 Markdown、TXT 和 DOCX 之间转换。原文与预览并排，表格和公式可以逐项核对。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-v3-cleanup-dark.png">
  <img src="assets/projects/cleantext-v3-cleanup-light.png" alt="CleanText Studio v3.0.0 Web 工作台处理叶面积测量笔记，左侧为 Markdown，右侧为带公式的预览" width="100%">
</picture>

**文档引擎**按确定性规则把段落、列表、表格与公式组织成文档树。桌面端可以把支持的 LaTeX 表达式转换成 Word 原生公式。**AI 写作**负责润色与改写，**指令工坊**用来设计、测试和复用写作指令。桌面版支持 llama.cpp 本地推理和自选云端模型。

**一个文档核心，四种使用场景。** Desktop 处理长文档，Web 打开即用，微信小程序「净文」方便手机端整理，Anna Edition 把文档处理接入 AI 工作空间。

[下载 Windows、macOS 或 Linux 版](https://github.com/SiriZhao/CleanText-Studio/releases/tag/v3.0.0) · [打开 Web 工作台](https://sirizhao.github.io/CleanText-Studio/) · [源码](https://github.com/SiriZhao/CleanText-Studio)

<details>
<summary>架构与产品设计 · 桌面、浏览器、微信和 Anna</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-ecosystem-dark.svg">
  <img src="assets/projects/cleantext-ecosystem-light.svg" alt="CleanText Studio 产品家族，涵盖桌面应用、Web、微信小程序净文与 Anna Edition" width="100%">
</picture>

- **Desktop 与 Web** 共享 React 19 界面，支持 12 种界面语言，包括从右向左排版的阿拉伯语。桌面端由 Tauri 2 的 Rust 宿主管理 Python sidecar，通过 JSON Lines 交换任务和结果。浏览器端把解析和转换移到 TypeScript Web Workers。
- **结构转换** 将 Markdown 解析为语法树，再映射到文档结构。导入 DOCX 时，支持的 OMML 公式进入公式语法树，便于保留上下标和分式等结构。桌面端提供 Qwen3.5 的 GGUF 模型管理，也支持通过 API 接入云端 AI。
- **净文 v2.0.0** 支持本地历史记录与 Word 导出。[小程序码](assets/projects/cleantext-wechat-code.webp) · [功能一览](assets/projects/cleantext-wechat-features.webp) · [版本信息](assets/projects/cleantext-wechat-about.webp)
- **Anna Edition** 通过 Executa 接入文件服务和模型能力，支持 DOCX 导入、结构整理与导出，已提交应用商店审核。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-architecture-dark.svg">
  <img src="assets/projects/cleantext-architecture-light.svg" alt="桌面端的 React 19 与 Tauri 2 连接 Python sidecar，由文档引擎处理结构，写作功能连接本地模型或云端 API" width="100%">
</picture>

[系统架构](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/ARCHITECTURE.md) · [Markdown 适配器](https://github.com/SiriZhao/CleanText-Studio/blob/main/src/cleantext_studio/document/adapters/markdown.py) · [公式转换](https://github.com/SiriZhao/CleanText-Studio/blob/main/src/cleantext_studio/math/omml_converter.py)

</details>

### 02 · PestMotion

**本科科研 · 运动智能与机器人系统** · `第一阶段实机联调完成`

在农业机器人的镜头里，目标会停顿、转向，也会短暂离开视野。传输和计算需要时间，机器人看到的画面总比现场慢一步。PestMotion（PM）研究的核心问题是，**怎样用带噪声、有延迟的观测，估计目标此刻的位置和接下来的运动？**

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/pestmotion-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-dark.svg">
  <img src="assets/profile/pestmotion-architecture-light.svg" alt="PestMotion 从视觉检测帧估计运动轨迹，机器人团队在 ROS 2 和 Gazebo 中研究建图与导航" width="100%">
</picture>

#### Algorithm · 运动智能

先把不同来源的检测结果统一成带时间戳的检测帧，再跨帧关联目标。Kalman 滤波器结合观测和历史运动状态，估计每个目标的位置与速度。这样，即使检测框有抖动，也能沿着同一条轨迹研究运动变化。

目标突然转向时，融合多个运动模型能比匀速预测更准吗？我用同一段录像测试单一模型和交互多模型（IMM）估计器，比较它们在**直行、加速和转弯**时的误差，以及预测时间拉长后误差怎样变化。

<details>
<summary>算法实验 · 身份关联、模型选择与预测校准</summary>

- **跟踪与身份管理** 利用 Mahalanobis 距离筛选与历史轨迹相符的观测，再通过全局匹配处理多个目标之间的竞争。结合轨迹生命周期，分析漏检、重现与身份切换。
- **多模型预测** 比较匀速（CV）、匀加速（CA）和简化转弯模型（CTRV-lite）。IMM 融合不同运动假设，自适应选择器则根据运动状态切换预测器。
- **影子评估（Shadow Evaluation）** 基线与其他预测器并行读取同一批观测。记录各自的预测，等对应时刻的观测到达后，再按预测时距比较位置误差和不确定区间的覆盖率。
- **多尺度预测** 按时间戳对齐间隔不均的观测。对每个目标分别统计不同预测时距的历史误差，据此调整各时间尺度的权重，再与匀速基线比较。
- **下一步实验** 把目标转向和通信延迟分开分析，研究哪些误差来自运动模型，哪些来自观测过时，再按模型和预测时距校准不确定性。

</details>

#### Vision · 计算机视觉与边缘智能

**Kendryte K230 / CanMV** 负责端侧视觉采集，主机接入 YOLO 检测流并用 OpenCV 处理图像。第一阶段完成了视觉端与主机工作台的实机联调。在 **NVIDIA Jetson Orin NX** 上，我关注采集、传输和推理各自要花多长时间，以及如何把每次预测对应到正确的源帧。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-studio-dark.png">
  <img src="assets/profile/pestmotion-studio-light.png" alt="PestMotion Studio 公开视频回放，第 480 帧的四条目标轨迹、预测表与运行测量" width="100%">
</picture>

[观看 12 秒实验回放（MP4）](assets/profile/pestmotion-workbench.mp4) · 公开回放使用通用 COCO 检测器，工作台同步显示四个跟踪目标、模型预测与运行时延。

<details>
<summary>边缘计算 · 数据通路与性能诊断</summary>

- **通信** UART 传递结构化观测，USB、TCP 与 RTSP 用于不同采集和传输场景。按帧序号、图像尺寸和时间戳对齐视频与检测结果，用 JSONL 保存可回放的记录。
- **视觉实验** 在实拍视频回放中对照整帧和局部裁剪的检测结果。合并重复框后，利用连续多帧的观测确认目标，再将图像坐标传给跟踪模块。
- **部署研究** 在 ARM64 Linux 环境下，研究 CUDA 与 TensorRT 推理、主机侧跟踪和端侧感知之间的任务分配。
- **稳定性** 用录制会话重现丢帧、断连与恢复过程，比较输入帧龄、处理延迟和吞吐量。对于预测任务，收到结果时这帧图像已经有多旧，与每秒能处理多少帧同样重要。

</details>

#### Robotics · 机器人与自主系统

**从观测到规划** 在机器人工作台中回放视觉检测和短时预测轨迹，按目标编号、时间戳与图像坐标对齐。沿着每条预测轨迹，都可以追溯到相应的观测帧。

**团队仿真** 在 ROS 2 Jazzy 与 Gazebo Harmonic 中，我们用 SLAM Toolbox 建图、用 Nav2 导航。重新载入地图后，机器人通过 AMCL 重新定位，再次抵达目标。二维栅格实验还覆盖了 A* 寻路、作物行间巡检和遇到动态障碍时的路径重规划。

**下一步** 我想把图像坐标映射到车体坐标系，结合相机、里程计和惯性传感器研究运动预测如何辅助规划。团队协作还包括感知计算平台、RoboMaster C 板与底盘控制系统的接口联调，面向自主巡检和多机器人协同。

### 03 · Alpha Mosaic

**面向 AI 智能体的量化研究工作台** · `v0.5.0 正式发布`

同一套策略，如果每笔交易的成交价都比预期差一点，结果会变多少？我用 Alpha Mosaic 把这个问题做成了一组可重复的对照实验。固定行情和五个样本外窗口，把单边滑点从 5 个基点调到 10 个基点，策略的模拟累计净收益率从 **6.85%** 变为 **6.42%**。

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/projects/alpha-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-dark.svg">
  <img src="assets/projects/alpha-architecture-light.svg" alt="一个 Agent Skill 连接 10 个 MCP 工具，在同一份行情快照上比较两种滑点假设下的模拟净收益率" width="100%">
</picture>

Codex、Claude Code 和 OpenCode 共用一个 **Agent Skill**。智能体通过 **10 个本地 MCP 工具** 获取行情、计算因子、查看证据和重跑实验。每次研究都保留数据快照，方便不同智能体从同一组观测出发，比较各自的解释。

[交互演示](https://sirizhao.github.io/alpha-mosaic/) · [研究案例](https://github.com/SiriZhao/alpha-mosaic/blob/v0.5.0/docs/research-walkthrough.md) · [源码](https://github.com/SiriZhao/alpha-mosaic) · [下载 v0.5.0](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.5.0)

<details>
<summary>研究架构 · 证据、情景对照与多智能体协作</summary>

- **任务分工** 由宿主编排研究和复核任务。CLI 和 MCP 共用 `ApplicationService`，由确定性代码完成数据对齐、风险计算与策略回放。
- **情景对照** 通过 `research_evidence` 按需调取原始记录，用 `research_scenario` 在同一份包含 502 个交易日的快照上调整手续费或滑点，逐个窗口分析差异。
- **研究笔记** 用 `research_note` 保存观点、依据和反例，下一次通过 `research_recall` 找回笔记，对照新的观察继续研究。

[架构](https://github.com/SiriZhao/alpha-mosaic/blob/v0.5.0/ARCHITECTURE.md) · [Skill](https://github.com/SiriZhao/alpha-mosaic/blob/v0.5.0/skills/alphamosaic/SKILL.md) · [情景对照实现](https://github.com/SiriZhao/alpha-mosaic/blob/v0.5.0/src/alphamosaic/core/agent_evidence.py)

</details>

### 04 · RecallForge Skill

**基于 Agent Skills 的交互式学习系统** · `v3.0.0 正式发布` · `多平台兼容性验证完成`

复习时，我常常能跟上解题过程，隔天换一道题却卡在同一步。RecallForge Skill（RFS）把课程资料组织成知识地图，按模块讲解，再用原创题引导主动回忆。答错后，它会指出最早出错的一步，按步骤给分，把薄弱点安排进后续复测。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/recallforge-loop-dark.svg">
  <img src="assets/projects/recallforge-loop-light.svg" alt="按知识地图学习，主动回忆，分步评分，根据薄弱点滚动复测，并保存状态供下一次学习使用" width="100%">
</picture>

**跨模型适配与教学评测已完成。** 我把教学规则、学科策略与宿主交互分开设计。学习者可以按时间和目标调整节奏，也可以带着错题、掌握程度和复测安排在新会话里接着学。

<details>
<summary>学习系统 · 状态管理、平台适配与评测方法</summary>

- 宿主适配器把原生控件或文本作答转成统一的学习事件。JSON Schema 描述学习快照，事件回放用于检查评分与跨会话恢复的一致性。
- 原创练习、变式复测与模拟考试分开组织。做错的题会在后续模块中换一个问法，检验知识能否迁移。
- 评测设计覆盖 **12 个原创场景、15 个维度**。评分与状态恢复适合用确定性检查，讲解准确性和习题质量则有独立评阅量规。

[学习状态结构](https://github.com/SiriZhao/recallforge-skill/blob/main/schemas/learning_state.schema.json) · [系统架构](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/architecture.md)

</details>

[安装包](https://github.com/SiriZhao/recallforge-skill/releases/tag/v3.0.0) · [源码](https://github.com/SiriZhao/recallforge-skill) · [教学评测方法](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/teaching-evaluation.zh-CN.md)

### 05 · C·Path

**Learn C by Doing · 浏览器里的 C 语言练习台** · `v1.0.0 · GitHub Pages`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-dark.svg">
  <img src="assets/projects/cpath-light.svg" alt="C·Path 的 12 章课程、200 道原创练习和 1,323 组本地测试。两数求和示例将 13 与 29 相加得到 42。" width="100%">
</picture>

学 C 时，我喜欢先改一行代码，猜一猜输出，再运行看看。C·Path 把这个过程放进了 **12 章可运行课程、200 道原创练习和 1,323 组本地测试**。从第一条输出到指针和动态内存，每章的示例都能直接修改、编译和运行。

[开始第一题](https://sirizhao.github.io/c-path/#/practice/orig-hello-world) · [学习台](https://sirizhao.github.io/c-path/) · [在线题库](https://sirizhao.github.io/c-path/#/bank) · [源码](https://github.com/SiriZhao/c-path)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-practice-dark.png">
  <img src="assets/projects/cpath-practice-light.png" alt="C·Path 的 CodeMirror 编辑器中打开两数求和程序，五组测试通过，自定义输入 13 和 29 得到 42" width="100%">
</picture>

在[两个整数求和](https://sirizhao.github.io/c-path/#/practice/orig-sum-two-integers)中输入 `13 29`，得到 `42`，再提交五组本地测试。CodeMirror 编辑器和运行结果并排显示。编译错误会标出行号，输出差异可以逐字对照。

<details>
<summary>浏览器编译、学习路线与深浅色界面</summary>

- **编译与执行** xcc-wasm 在浏览器内编译 C 程序。隔离的 iframe 启动 Web Worker，代码相同时复用编译产物，每组测试重新创建 WebAssembly 实例、内存、标准流和临时文件系统。
- **练习与复习** React 19、TypeScript 和 Vite 按需加载课程与工作区。手机端可在题目、代码和结果之间切换。草稿和进度保存在浏览器中，支持 JSON 备份与恢复。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-home-dark.png">
  <img src="assets/projects/cpath-home-light.png" alt="C·Path 学习台展示章节、知识点、学习进度和最近练习" width="100%">
</picture>

[六条专项路线](https://github.com/SiriZhao/c-path/blob/main/docs/practice-trails.md) · [运行器设计](https://github.com/SiriZhao/c-path/blob/main/docs/runtime.md) · [编译与执行源码](https://github.com/SiriZhao/c-path/blob/main/src/lib/runtime/worker.js) · [浅色](assets/projects/cpath-home-light.png) · [深色](assets/projects/cpath-home-dark.png)

</details>

## 技术与工具

| 方向 | 常用技术与项目实践 |
| --- | --- |
| **编程** | `Python` `C` `JavaScript` `TypeScript` `SQL`<br>用 C 学习指针和数据结构，用 Python 实现算法、分析实验数据。 |
| **应用 AI** | `LLM APIs` `llama.cpp` `GGUF`<br>CleanText 接入本地与云端模型，把修改建议和原文并排展示。 |
| **智能体** | `Agent Skills` `MCP` `Pydantic` `JSON Schema` `SQLite`<br>用结构化输出整理 Alpha Mosaic 的研究证据，保存 RecallForge 的学习状态。 |
| **视觉** | `OpenCV` `YOLO` `Kalman` `IMM`<br>用同一段视频比较多目标跟踪效果和不同预测时距下的轨迹误差。 |
| **边缘** | `K230` `CanMV` `Jetson Orin NX` `ARM64 Linux` `UART` `RTSP`<br>按时间戳对齐视频和检测帧，分析采集、传输与推理耗时。 |
| **机器人** | `ROS 2 Jazzy` `Gazebo Harmonic` `SLAM Toolbox` `Nav2` `AMCL`<br>在团队仿真中研究建图、重定位与动态避障。 |
| **软件** | `React 19` `Vite` `Tauri 2` `Rust` `FastAPI` `WebAssembly`<br>桌面端用 Python sidecar，浏览器用 Web Worker，让界面在处理任务时保持响应。 |
| **文档** | `Markdown AST` `OOXML` `DOCX` `OMML` `LaTeX` `OCR`<br>转换文档时保留公式与表格结构，从扫描件中提取课程资料。 |
| **数据** | `NumPy` `pandas` `OpenBB` `QuantStats` `PyPortfolioOpt`<br>对齐时间序列，计算风险指标，用同一份数据比较不同假设。 |
| **DevOps** | `Git` `GitHub Actions` `Docker` `pytest` `Vitest` `Playwright` `Ruff` `Pyright`<br>用 Shell 和 PowerShell 串联静态检查、回归测试与跨平台构建。 |

## 探索方向

#### 软件如何帮助人解决问题

- **人工智能应用** 怎样让写作和学习工具给出便于理解、修改和复用的结果？
- **智能体与多智能体系统** 多个智能体怎样共享上下文、保留分歧，并为决策提供依据？
- **软件系统与算法工程** 怎样把一个实验算法做成易于测试、能在不同设备上运行的软件？

#### 机器如何感知与行动

- **计算机视觉与智能感知** 面对遮挡和观测噪声，怎样维持连续的目标身份与运动估计？
- **嵌入式系统与边缘智能** 在算力、功耗与延迟之间，哪些任务适合放在设备端？
- **机器人与智能装备** 怎样把视觉、电子硬件、机械结构和控制系统放在同一条时间线上调试？

#### 我想继续研究的应用场景

- **智能驾驶与自主系统** 学习多传感器融合，理解动态环境中的轨迹预测和规划。
- **智慧农业与精准农业** 结合农学背景，研究作物行间的感知、巡检与空间覆盖。
- **智能制造与工业自动化** 探索机器视觉在在线检测、设备协作和生产过程反馈中的应用。

## 学习与工程实践

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/learning-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/learning-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/learning-dark.svg">
  <img src="assets/profile/learning-light.svg" alt="探索问题、学习原理、设计方案、动手实验、构建系统、验证与迭代" width="100%">
</picture>

我常从一个能重现的小例子开始。比如把一个带分式的段落从 Word 导入再导出，检查公式还能否编辑。同一个例子既能帮我读懂文档格式，也能写进回归测试。

我用规格和样例明确预期，借助 AI 查阅资料、比较设计、补充测试。做研究时保留实验输入与评估方法，做开源产品时把可运行的示例、文档与版本一起发布。

## 其他项目

- [**RecallForge AI**](https://github.com/SiriZhao/recallforge-ai) · 独立的课程复习工作台，从 PDF 和扫描件提取内容，支持资料溯源、模拟考试和 Anki 导出。[v0.6.0](https://github.com/SiriZhao/recallforge-ai/releases/tag/v0.6.0)
- [**Meridian Alpha**](https://github.com/SiriZhao/meridian-alpha) · 组合决策研究工具，用 SQLite 模拟账本串联市场数据、结构化研究和风险检查，便于回看每一步的依据。

## 开源与协作

我欢迎应用 AI、软件系统、计算机视觉、嵌入式与机器人方向的科研合作和实习机会。对项目有想法，也可以直接提交 Issue、改进文档或贡献代码。

## GitHub 贡献

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
  <img src="assets/generated/activity-light.svg" alt="蓝色贪吃蛇沿着 Siri Zhao 过去一年的 GitHub 贡献日历移动，逐格收集青绿色的贡献方块" width="100%">
</picture>

[浏览公开仓库](https://github.com/SiriZhao?tab=repositories)

## 联系与交流

<p align="center">一段有趣的代码、一个值得重做的实验，或一个你想一起解决的问题，都欢迎来聊。</p>
<p align="center"><a href="https://github.com/SiriZhao">@SiriZhao</a> · <a href="https://github.com/SiriZhao/CleanText-Studio/discussions">项目讨论</a> · <a href="#user-content-关于我">回到开头 ↑</a></p>
