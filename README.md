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

把一页笔记导出为 Word 时，公式怎样才能继续编辑？多个 AI 智能体给出不同结论时，怎样找到它们各自的依据？把相机接到机器人上，从拍下画面到处理完这一帧，目标已经移动了多远？

这些问题成了我做开源项目和科研实验的起点。目前，我一边开发**应用 AI 与多智能体系统**，一边研究**计算机视觉、运动预测与嵌入式计算**，探索软件里的算法如何在真实设备上工作。

## 代表项目

01 [**CleanText Studio**](#user-content-01--cleantext-studio) · 智能文档 · v3.0.0 稳定版<br>
02 [**PestMotion**](#user-content-02--pestmotion) · 运动预测 · 一期实机联调完成<br>
03 [**Alpha Mosaic**](#user-content-03--alpha-mosaic) · 多智能体研究 · v0.3.0-rc1<br>
04 [**RecallForge Skill**](#user-content-04--recallforge-skill) · 跨平台学习 · v3.0.0<br>
05 [**C·Path**](#user-content-05--cpath) · 浏览器编程 · 48 道原创练习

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

在农业机器人的镜头里，目标会停顿、转向，也会短暂离开视野。从相机拍下画面到机器人用上这条信息，传输和计算都要花时间。PestMotion（PM）研究的核心问题是，**怎样用带噪声、有延迟的观测，估计目标此刻的位置和接下来的运动？**

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/pestmotion-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-dark.svg">
  <img src="assets/profile/pestmotion-architecture-light.svg" alt="PestMotion 研究示意图，视觉端输出检测帧，算法估计轨迹，机器人方向研究规划接口与覆盖仿真。" width="100%">
</picture>

#### Algorithm · 运动智能

先把不同来源的检测结果统一成带时间戳的检测帧，再跨帧关联目标。Kalman 滤波器结合观测和历史运动状态，估计每个目标的位置与速度。这样，即使检测框有抖动，也能沿着同一条轨迹研究运动变化。

目标突然转向时，融合多个运动模型能比匀速预测更准吗？我把同一段录像交给各个单一模型和交互多模型（IMM）估计器，比较它们在**直行、加速和转弯**时的误差，以及预测时间拉长后误差怎样变化。

<details>
<summary>算法实验 · 身份关联、模型选择与预测校准</summary>

- **跟踪与身份管理** 利用 Mahalanobis 距离筛选与历史轨迹相符的观测，再通过全局匹配处理多个目标之间的竞争。结合轨迹生命周期，分析漏检、重现与身份切换。
- **多模型预测** 比较匀速（CV）、匀加速（CA）和简化转弯模型（CTRV-lite）。IMM 融合不同运动假设，自适应选择器则根据运动状态切换预测器。
- **影子评估（Shadow Evaluation）** 基线与其他预测器并行读取同一批观测。记录各自的预测，等对应时刻的观测到达后，再按预测时距比较位置误差和不确定区间的覆盖率。
- **下一步实验** 把目标转向和通信延迟分开分析，研究哪些误差来自运动模型，哪些来自观测过时，再按模型和预测时距校准不确定性。

</details>

#### Vision · 计算机视觉与边缘智能

**Kendryte K230 / CanMV** 负责端侧视觉采集，主机接入 YOLO 检测流并用 OpenCV 处理图像。边缘计算研究以 **NVIDIA Jetson Orin NX** 为平台。第一阶段完成了视觉端与主机工作台的实机联调。现在我在研究如何把采集、传输和推理的耗时分开测量，让每个预测都能对应到正确的源帧。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-studio-dark.png">
  <img src="assets/profile/pestmotion-studio-light.png" alt="PestMotion Studio 公开视频回放，第 480 帧的四条目标轨迹、预测表与运行测量" width="100%">
</picture>

[观看 12 秒实验回放（MP4）](assets/profile/pestmotion-workbench.mp4) · 公开回放使用通用 COCO 检测器，工作台同步显示四个跟踪目标、模型预测与运行时延。

<details>
<summary>边缘计算 · 数据通路与性能诊断</summary>

- **通信** UART 传递结构化观测，USB、TCP 与 RTSP 用于不同采集和传输场景。按帧序号、图像尺寸和时间戳对齐视频与检测结果，用 JSONL 保存可回放的记录。
- **部署研究** 在 ARM64 Linux 环境下，研究 CUDA 与 TensorRT 推理、主机侧跟踪和端侧感知之间的任务分配。
- **稳定性** 用录制会话重现丢帧、断连与恢复过程，比较输入帧龄、处理延迟和吞吐量。对于预测任务，收到结果时这帧图像已经有多旧，与每秒能处理多少帧同样重要。

</details>

#### Robotics · 机器人与自主系统

**当前研究**聚焦运动预测与规划接口。跟踪结果按目标编号、时间和图像坐标组织，给规划模块提供短时轨迹和建议。团队在离线栅格仿真中研究 A* 寻路、未知区域探索和农业行间覆盖，用来比较不同巡检路线的效率。

**后续路线**从相机标定和图像坐标到机器人坐标的映射开始，再结合相机、里程计与惯性传感器研究多传感器融合。与团队协作的方向包括 RoboMaster C 板、底盘控制系统与感知计算平台的接口联调。我计划进一步学习 ROS 2 与 Nav2，探索自主巡检、协同导航和智能装备作业。

### 03 · Alpha Mosaic

**面向智能体的数据与量化研究系统** · `v0.3.0-rc1 预发布`

一份研究报告里，哪些结论来自原始数据，哪些来自计算，哪些是智能体的解释？Alpha Mosaic 把这三者关联起来，让读者能回到原始输入，重新计算并比较结论。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-dark.svg">
  <img src="assets/projects/alpha-architecture-light.svg" alt="Agent Skills 通过 MCP 调用统一应用服务，将外部智能体的结构化证据与确定性因子和风险计算汇入研究报告" width="100%">
</picture>

五个 **Agent Skills** 通过 MCP 调用统一的应用服务。多个智能体可以分工收集材料和比较观点，外部适配器把来源与结果整理成结构化证据。因子和风险指标由确定性代码计算，报告保留输入与计算依据。

<details>
<summary>系统设计 · 外部智能体、任务状态与复现实验</summary>

- **编排** CLI 与 MCP 共用 `ApplicationService`。外部智能体在独立进程中运行，适配器解析 NDJSON 事件，SQLite 持久化任务状态，便于跨进程查询进度和结果。
- **工具集成** OpenBB 提供数据获取接口，TradingAgents 适配器把外部研究任务接入同一套证据结构。
- **研究案例** 以 250 个对齐交易日的历史数据为例，先用 QuantStats 分析波动、回撤和相关性，再用 PyPortfolioOpt 研究约束下的最小波动组合。保留输入哈希和计算假设，便于复现与比较。

[研究案例与测试记录](https://github.com/SiriZhao/alpha-mosaic/blob/v0.3.0-rc1/reports/ALPHA_MOSAIC_V0.3.0_DELIVERY.md) · [证据结构](https://github.com/SiriZhao/alpha-mosaic/blob/v0.3.0-rc1/src/alphamosaic/reporting/external_evidence.py)

</details>

[源码](https://github.com/SiriZhao/alpha-mosaic) · [预发布版本](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.3.0-rc1) · [该版本架构](https://github.com/SiriZhao/alpha-mosaic/blob/v0.3.0-rc1/ARCHITECTURE.md)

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

**Learn C by Doing · 浏览器端交互式 C 语言学习工作台** · `GitHub Pages 在线体验`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-dark.svg">
  <img src="assets/projects/cpath-light.svg" alt="C·Path 的两数求和练习，输入 13 和 29，输出 42。共 48 道原创练习、240 个本地测试" width="100%">
</picture>

学 C 时，我想把题目、代码和运行结果放在同一个屏幕上。打开 C·Path，选一道题就能输入数据、编译运行、查看标准输出和编译诊断。比如下面这道题，输入 `13 29`，程序输出 `42`，接着可以运行五组本地测试。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-practice-dark.png">
  <img src="assets/projects/cpath-practice-light.png" alt="C·Path 在线练习工作台，两个整数求和的 C 程序、标准输入、输出 42 和本地测试通过状态" width="100%">
</picture>

**48 道完整原创练习，240 个本地测试。** Sandrun/xcc 在 iframe 与 Web Worker 沙箱中执行 C 程序。运行器把编译错误、超时、退出码和输出分别交给界面，方便判断是语法、运行过程还是答案出了问题。

[立即练习](https://sirizhao.github.io/c-path/) · [试试两数求和](https://sirizhao.github.io/c-path/#/practice/orig-sum-two-integers) · [源码](https://github.com/SiriZhao/c-path)

<details>
<summary>学习路线、浏览器运行时与深浅色界面</summary>

从表达式、循环到数组、函数与指针，练习按知识主题组织，附带分步提示。React 19、TypeScript 与 Vite 构建响应式界面，localStorage 保存草稿、测试进度和学习记录。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-home-dark.png">
  <img src="assets/projects/cpath-home-light.png" alt="C·Path 学习首页，包含学习路线、题库和练习入口" width="100%">
</picture>

[浅色界面](assets/projects/cpath-home-light.png) · [深色界面](assets/projects/cpath-home-dark.png) · [浏览器运行时](https://github.com/SiriZhao/c-path/blob/main/src/lib/runtime/browser-adapter.ts)

</details>

## 技术与工具

#### 编程基础与软件系统

- **语言与计算机基础** 用 Python 实现算法、分析实验数据，用 C 学习指针、内存和数据结构。用 JavaScript、TypeScript 编写交互界面，用 SQL 查询学习状态与研究记录。
- **应用架构** CleanText 采用 React、Vite、Tauri 2 和 Rust 宿主，通过进程间通信调用 Python 引擎。RecallForge AI 用 FastAPI 提供 REST API，异步处理资料解析和学习包生成。
- **文档与产品工程** 从 Markdown AST 到 OOXML、DOCX、OMML 和 LaTeX，重点是保存文档结构。扫描件通过 OCR 提取文本。界面设计涉及多语言排版、键盘操作、响应式布局与深浅色主题。

#### 人工智能与研究计算

- **大模型应用** 把 LLM API、llama.cpp 与 GGUF 本地模型接入写作工作流，利用结构化输出把模型建议接回应用。
- **智能体系统** 通过 Agent Skills 组织任务，用 MCP 连接工具，以 Pydantic 和 JSON Schema 描述输入输出。独立进程、事件记录和 SQLite 支持多智能体编排与上下文恢复。
- **数据与实验** NumPy、pandas 用于数值处理和时间序列对齐，JSONL 用于逐帧回放。用 OpenBB、QuantStats 和 PyPortfolioOpt 完成数据获取、风险分析与组合实验。

#### 智能设备与工程验证

- **视觉与算法** 从 OpenCV 和 YOLO 检测流出发，研究数据关联、Kalman 滤波和多模型轨迹预测。用相同输入比较模型误差、预测时距和处理开销。
- **嵌入式与机器人** K230、CanMV 与 Jetson Orin NX 构成边缘计算研究平台。关注 UART、USB、TCP、RTSP 数据链路，结合离线仿真研究空间映射与路径规划。
- **测试与交付** 用 pytest、Vitest 和 Playwright 覆盖算法、界面与完整操作流程，通过 Ruff、Pyright 做静态检查。Git、Shell、PowerShell、Docker 和 GitHub Actions 支撑 Linux 环境、跨平台构建、回归与发布。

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

## GitHub 活动

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
  <img src="assets/generated/activity-light.svg" alt="按最近推送日期排列的三个公开原创仓库，时间采用 UTC" width="100%">
</picture>

[浏览公开仓库](https://github.com/SiriZhao?tab=repositories) · [活动图更新记录](https://github.com/SiriZhao/SiriZhao/actions/workflows/activity.yml)

## 联系与交流

<p align="center">一段有趣的代码、一个值得重做的实验，或一个你想一起解决的问题，都欢迎来聊。</p>
<p align="center"><a href="https://github.com/SiriZhao">@SiriZhao</a> · <a href="https://github.com/SiriZhao/CleanText-Studio/discussions">项目讨论</a> · <a href="#user-content-关于我">回到开头 ↑</a></p>
