<p align="right"><a href="README.md">English</a> · <strong>简体中文</strong> · <a href="https://sirizhao.github.io/zh/">个人网站 ↗</a></p>

<div>
<a href="https://sirizhao.github.io/zh/"><picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/hero-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/hero-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/hero-dark.svg">
  <img src="assets/profile/hero-light.svg" alt="Siri Zhao · 南京农业大学 2025 级本科生 · AI Agent / Robotics / Software" width="100%">
</picture></a>
</div>

<p align="center"><strong>本科生·持续学习者·跨学科探索者·开源贡献者</strong></p>

<p align="center"><a href="#代表项目">项目</a> · <a href="#02--pestmotion">科研</a> · <a href="#技术与工具">技术栈</a> · <a href="#开源贡献">开源贡献</a> · <a href="#探索方向">兴趣</a> · <a href="#联系与交流">联系</a></p>

## 关于我

我是 **Siri Zhao**，南京农业大学 **2025 级本科生**，主修**农学**，辅修**计算机科学与技术**。

我做的工具，大多是自己上课时想用的。整理实验笔记时，我想把公式带进 Word 里接着改，于是有了 **CleanText Studio**。学算法时，我想看看换一组输入会影响哪一步，就做了 **CodeTrail**。

我的本科科研项目 **PestMotion** 把农学和计算机科学连在了一起。我在研究怎样让农业机器人在枝叶间跟住移动的小目标，这也是我学习**计算机视觉和嵌入式系统**的动力。我也对多智能体协作感兴趣，尤其想看不同的智能体怎样用同一份数据检验各自的猜想。

## 代表项目

01 [**CleanText Studio**](#01--cleantext-studio) · 智能文档 · v3.5.0<br>
02 [**PestMotion**](#02--pestmotion) · 农业机器人 · [目标跟踪演示](https://sirizhao.github.io/zh/#identity)<br>
03 [**CodeTrail**](#03--codetrail) · 编程与备考 · v2.2.0<br>
04 [**Alpha Mosaic**](#04--alpha-mosaic) · 智能体量化研究 · v0.8.0<br>
05 [**RecallForge Skill**](#05--recallforge-skill) · 交互式学习 · v3.0.0

### 01 · CleanText Studio

**本地优先的智能文档工作台** · `v3.5.0 稳定版`

照片里一片叶子占了 12,800 个像素，按每厘米 40 个像素换算，叶面积是 **8 cm²**。把这页 Markdown 笔记导出到 Word 时，CleanText 会补齐粘贴时漏掉的表格分隔线，还能把计算过程转成可编辑的公式。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-35-conversion-dark.png">
  <img src="assets/projects/cleantext-35-conversion-light.png" alt="CleanText Studio v3.5.0 Web 并排显示 Markdown 原文与转换预览，表格恢复为四行三列，叶面积计算结果为 8 cm²" width="100%">
</picture>

**桌面版和网页版**共用一套 Rust 表格解析器。Markdown、TXT 和 DOCX 可以相互转换，文件队列一次能放入 100 份文档，切换文件时各自保留草稿。写作时，我在**指令工坊**里试用、保存常用的润色指令。桌面版可以用 llama.cpp 在本地运行模型，也可以接入云端 AI。

写长文时我习惯用桌面版，临时转一份文件就打开网页版。手机上有微信小程序「**净文**」，在 AI 工作空间里则可以用 **Anna Edition** 整理文档。

[下载 Windows、macOS 或 Linux 版](https://github.com/SiriZhao/CleanText-Studio/releases/tag/v3.5.0) · [打开 Web 工作台](https://sirizhao.github.io/CleanText-Studio/) · [源码](https://github.com/SiriZhao/CleanText-Studio)

<details>
<summary>四种产品形态与文档引擎</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-ecosystem-dark.svg">
  <img src="assets/projects/cleantext-ecosystem-light.svg" alt="CleanText Studio 产品家族，涵盖桌面应用、Web、微信小程序净文与 Anna Edition" width="100%">
</picture>

- **桌面与浏览器** 两端共用一套支持 12 种语言的 React 19 界面。桌面端的 Tauri 2 宿主通过 JSON Lines 把任务发给 Python sidecar，由它调用 Rust 原生库。浏览器端则把同一套扫描器编译成 WebAssembly，放进 Web Worker 运行。
- **结构转换与自动化** 引擎把 Markdown 语法树和 Word 的 OMML 公式映射到文档树中，保留分式、上下标等结构。脚本和智能体可以通过命令行工具 `cts` 或本地 MCP 服务 `cts-mcp` 调用这套引擎。
- **正在打磨的细节** 导出到 Word 时，像 8 cm² 这样的测量值应该和前后的文字排在一起。这是我在 [v3.5.1](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/release/v3.5.1.zh-CN.md) 中着手改进的地方。
- **净文 v2.0.0** 支持本地历史记录与 Word 导出。[小程序码](assets/projects/cleantext-wechat-code.webp) · [功能一览](assets/projects/cleantext-wechat-features.webp) · [版本信息](assets/projects/cleantext-wechat-about.webp)
- **Anna Edition** 通过 Executa 接入文件服务和模型能力，支持 DOCX 导入、结构整理与导出，已提交应用商店审核。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-architecture-dark.svg">
  <img src="assets/projects/cleantext-architecture-light.svg" alt="桌面端的 Python 引擎调用 Rust 原生表格扫描器，Web Worker 加载同一份 Rust 源码编译的 WebAssembly 模块" width="100%">
</picture>

[结构内核](https://github.com/SiriZhao/CleanText-Studio/blob/v3.5.0/docs/architecture/structure-core.md) · [CLI 与 MCP](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/AUTOMATION.md) · [Rust 源码](https://github.com/SiriZhao/CleanText-Studio/blob/v3.5.0/engine/src/lib.rs)

</details>

### 02 · PestMotion

**本科科研 · 智能农业机器人** · `第一阶段实机联调完成`

两只小虫钻到叶片背后，过了一会儿，左右两边各出来一只。**它们是擦肩而过，还是各自折返了？** 农业机器人沿着作物行巡检时，既要分清眼前这只虫是哪一只，也要判断下一帧该往哪里找它。

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/pestmotion-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-dark.svg">
  <img src="assets/profile/pestmotion-architecture-light.svg" alt="PestMotion 的三个研究方向涵盖双摄检测、短时运动预测和作物行间导航仿真。" width="100%">
</picture>

#### Algorithm · 目标交错时，怎样跟住同一只虫

我在仿真里反复回放两条轨迹，分别改变目标间距、采样频率和检测框中心的抖动幅度。两条轨迹靠得很近时，我先用 **IDF1** 看跟踪器能否一直认对目标，再逐帧倒回去，找出两个编号从哪一帧开始对调。

我把多尺度预测接入了 **Jetson Orin NX** 上的工作台。回放实机录下的检测结果时，我常把画面停在目标转向的那一帧，看看当时的预测，再往后放几帧，对照目标实际走到了哪里。

[看看叶片背后的两种走法](https://sirizhao.github.io/zh/#identity) · [试着调整预测时长](https://sirizhao.github.io/zh/#research)

**跳起来之后，预测点什么时候开始往下走？**

<div>
<a href="https://sirizhao.github.io/zh/#jump"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-studio-dark.png">
  <img src="assets/profile/pestmotion-studio-light.png" alt="昆虫越过最高点开始下降。蓝线记录已走过的轨迹，橙点标出三个时刻的预测位置，右侧曲线按时间展开。" width="100%">
</picture></a>
</div>

[播放起跳与落地 · 15 秒](https://sirizhao.github.io/zh/#jump) · [下载 MP4](assets/profile/pestmotion-workbench.mp4)

蓝线是已经走过的轨迹，橙点是多尺度模型对接下来 50、100 和 250 毫秒的预测。第二遍放慢到四分之一速，图上的空心圆是 100 毫秒前给出的预测，可以沿着蓝线看它们落得准不准。

<details>
<summary>检测框怎样接成轨迹，几种预测方法怎样比较</summary>

- **目标关联**　先用马氏距离筛选可能的匹配，再为所有轨迹统一分配检测框，用卡尔曼滤波更新位置和速度。
- **运动模型**　比较匀速（CV）、匀加速（CA）和简化转弯模型（CTRV-lite）。交互多模型（IMM）估计器融合不同运动假设，自适应选择器则随运动状态切换预测器。
- **多尺度预测**　短时间内的轨迹能更快反映转弯，较长的观测窗口有助于平滑抖动。预测器根据近期误差，分别为每个目标、每个预测时距调整长短观测窗口的权重。
- **影子评估**　让几个预测器同时读取相同的观测，比较位置误差，再看后续观测有多大比例落在各自的预测区间内。

</details>

#### Vision · 两路相机，四个视图

看全图，能知道虫子在植株的什么位置。放大局部，细小的目标就更容易辨认。最近一次实机联调中，**Kendryte K230** 把两路 **1080p** 视频传到 Jetson。每路画面的全图和一个局部区域分别做检测，合并重叠框后，再用这一帧更新一次轨迹。

Windows 工作台能并排查看两路画面。我可以从检测框一路查回原始帧，对着时间戳看采集、传输、解码和推理各花了多久。

<details>
<summary>从 K230 采集到 Jetson 推理，再回到录像里的那一帧</summary>

- **采集与传输**　K230 运行 CanMV，通过 USB 传输 H.264 视频。我也用 UART 传递结构化观测，通过 TCP、RTSP 接入网络视频流。
- **边缘推理**　Jetson 用 NVDEC 分别解码两路视频，再用 TensorRT 和 CUDA Graphs 把同一帧的全图和局部成对送入模型。两路相机各自维护跟踪状态，我用 OpenCV 对照原始画面和 YOLO 检测框。
- **回放定位**　导出录像时保留原始时间戳，逐帧关联 JSONL 记录。这样既能回看某个检测结果为什么来得晚，也能对照目标转弯时两路相机各自拍到了什么。

</details>

#### Robotics · 什么时候该换个角度再看一眼

假如机器人预测的是 100 毫秒后的位置，消息在路上花了 60 毫秒，规划模块就还有 40 毫秒可以用。我用 **ROS 2 和 DDS** 回放两路仿真数据，在其中一路读取时插入停顿。恢复之后，再对照收发两端的时间戳，看旧观测会不会挤在一起涌过来。

**团队仿真**　在 Gazebo 里，我们用扩展卡尔曼滤波器融合车轮里程计和惯性测量数据，用 SLAM Toolbox 建图，再通过 AMCL 定位，让 Nav2 引导机器人返回目标点。我们还在栅格地图里用 A* 研究作物行间巡检和遇到移动障碍时的路径重规划。

**下一步**　我想先把图像里的目标位置映射到车体坐标系，再比较两种巡检策略。叶片挡住视线时，是原地等目标重新出现，还是移到另一个角度再看？团队也计划联调感知计算平台、RoboMaster C 板和底盘控制系统。

### 03 · CodeTrail

**码途 · 在浏览器里学编程、练算法、做模拟卷** · `v2.2.0`

学算法时，我喜欢改几行代码，看看结果从哪一步开始变。码途把编辑器、运行结果和算法演示放在一起，现有 **41 个科目、944 节课、3,064 道练习和 166 套模拟卷**。这次还为中英文各写了 **18 篇图解**，配了一本可以打印的练习册。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-dark.svg">
  <img src="assets/projects/codetrail-light.svg" alt="在下标 2 插入 7，原来的 12、9、8 依次右移一位。" width="100%">
</picture>

把 `7` 插到顺序表 `[3, 5, 8, 9, 12]` 的下标 2 处，究竟要移动几个元素？下面这份答卷写对了最终顺序，却把表长当成了移动次数。码途逐步给分，点开就能看出那 3 分丢在了哪里。

[打开码途](https://sirizhao.github.io/code-trail/?lang=zh) · [试做这道插入题](https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?task=pen-dsa-insert) · [编程图解](https://sirizhao.github.io/code-trail/guides/) · [项目仓库](https://github.com/SiriZhao/code-trail)

<details>
<summary>查看 7 分答卷与逐步解析</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-written-zh-dark.png">
  <img src="assets/projects/codetrail-written-zh-light.png" alt="第一步得 3 分，最后的顺序得 4 分。第二步填了表长 5，实际需要移动 3 个元素。" width="100%">
</picture>

表里有 5 个数，前两个不用动。从后往前依次挪动 12、9 和 8，就腾出了放 7 的位置。

扫一下 A4 试卷上的二维码，浏览器就会用卷面语言打开同一套题。每套卷子单独保存草稿，交卷后，作答过但没拿满分的题会自动进入错题本。

</details>

<details>
<summary>跟着程序推演最短路，再动手写个 Python 小项目</summary>

在[最短路课程](https://sirizhao.github.io/code-trail/?lang=zh#/courses/dsa-17)里，从 0 直达 1 要花 9，经节点 2 中转只要 1 + 2。Python 程序边运行边记录每一步的状态。拖动滑块，看看距离表里的 9 在哪一步变成了 3。还可以改一改边的权重，重新推演。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-zh-dark.png">
  <img src="assets/projects/codetrail-zh-light.png" alt="推演到第 5 步，经节点 2 中转，到达节点 1 的费用从 9 降至 3。" width="100%">
</picture>

- **课程与练习** 12 套学习计划把课程和练习串在一起。实际输出和预期有出入时，编辑器会标出第一个不同的字符。
- **浏览器运行时** 前端用 React 19、TypeScript 和 Vite，按需加载编辑器和运行环境。八种语言能在浏览器里直接运行。C 代码用 xcc-wasm 编译，Python 使用 WebAssembly 版 CPython，程序在 Web Worker 中执行。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-project-zh-dark.png">
  <img src="assets/projects/codetrail-project-zh-light.png" alt="Python 姓名牌练习，代码编辑器旁显示六组测试的运行结果。" width="100%">
</picture>

[做一张姓名牌](https://sirizhao.github.io/code-trail/?lang=zh#/practice/project-python-badge) · [练习「最省的车票」](https://sirizhao.github.io/code-trail/?lang=zh#/practice/dsa-dijkstra) · [模拟卷目录](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md) · [练习册 (PDF)](https://sirizhao.github.io/code-trail/worksheets/zh.pdf) · [下载 v2.2.0](https://github.com/SiriZhao/code-trail/releases/tag/v2.2.0)

</details>

### 04 · Alpha Mosaic

**用智能体做量化研究** · `v0.8.0`

一套策略能跑赢指数，有多少功劳算在一只股票头上？我重跑了 **2015 至 2025 年**的历史回测，第二次选股时把英伟达剔除，基准指数保持原样。与标普 500 全收益指数相比，策略的年化收益从**领先 0.56 个百分点**变成了**落后 0.28 个百分点**。

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/projects/alpha-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-dark.svg">
  <img src="assets/projects/alpha-architecture-light.svg" alt="6 个 Agent Skills 通过 3 个 MCP 服务调用研究、证据核验和实验工具，分别为 10、4 和 14 个。剔除英伟达后，策略相对指数的年化收益从领先 0.56 个百分点变为落后 0.28 个百分点。" width="100%">
</picture>

我把研究流程整理成了 **6 个 Agent Skills**。一个智能体跑回测，另一个核对数据和交易成本，还可以让第三个换个假设再算一遍。它们通过 3 个本地 MCP 服务调用 **28 个工具**。

[交互回测](https://sirizhao.github.io/alpha-mosaic/zh/#stress) · [实验方法与结果](https://github.com/SiriZhao/alpha-mosaic/blob/main/docs/reference/nvda-stress.md) · [源码](https://github.com/SiriZhao/alpha-mosaic) · [下载 v0.8.0](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.8.0)

<details>
<summary>智能体怎样接着同一次实验往下做</summary>

- **发起研究** 在 Codex、Claude Code 或 OpenCode 中跑完一次研究，就能把 `run_id` 交给另一个智能体。命令行和 MCP 服务共用 `ApplicationService`，按同一套规则计算持仓、成交和费用。
- **核对证据** 对照两次运行的数据指纹、信息截止日、代码版本和成本假设。英伟达这组实验覆盖 2,766 个交易日，单边交易成本设为 15 个基点。
- **设计实验** 智能体登记数据集，保存实验方案，再交给本地队列运行。从报告里的结果可以一路查回当初的方案。

[智能体工作流与 MCP 工具](https://github.com/SiriZhao/alpha-mosaic/blob/v0.8.0/docs/agent-suite.md)

</details>

### 05 · RecallForge Skill

**用 Agent Skills 做交互式学习辅导** · `v3.0.0 正式发布` · `多平台兼容性验证完成`

看例题时，每一步好像都懂了。第二天换一道题，偏偏又卡在同一个地方。我做 RecallForge Skill，就是想把这些容易卡住的地方挑出来，隔一阵再练。它把讲义整理成知识地图，分模块讲解，再用原创题引导主动回忆。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/recallforge-loop-dark.svg">
  <img src="assets/projects/recallforge-loop-light.svg" alt="按知识地图学习，主动回忆，分步评分，根据薄弱点滚动复测，并保存状态供下一次学习使用" width="100%">
</picture>

拿[光合作用这节课](https://github.com/SiriZhao/recallforge-skill/blob/main/evaluation/scenarios/biology-01.json)来说，先讲清光反应和暗反应的区别，再出一道新题，等我答完才给反馈。遇到多步题，它会按步骤给分，指出从哪里开始出错，过几节课再换个问法考一次。

<details>
<summary>学习系统 · 状态管理、平台适配与评测方法</summary>

- 宿主适配器把原生控件或文本作答转成统一的学习事件。JSON Schema 描述学习快照，事件回放用于检查评分与跨会话恢复的一致性。
- 学习者可以按自己的目标和时间调整节奏。换个会话，也能带着错题、掌握进度和复测安排接着学。不同学科可以选用不同的教学策略。
- 已完成跨模型适配和教学评测。评测围绕 **12 个原创场景、15 个维度**展开，既检查评分和跨会话续学，也从讲解是否准确、习题设计是否合适等方面评阅教学内容。

[学习状态结构](https://github.com/SiriZhao/recallforge-skill/blob/main/schemas/learning_state.schema.json) · [系统架构](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/architecture.md)

</details>

[安装包](https://github.com/SiriZhao/recallforge-skill/releases/tag/v3.0.0) · [源码](https://github.com/SiriZhao/recallforge-skill) · [教学评测方法](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/teaching-evaluation.zh-CN.md)

## 技术与工具

| 方向 | 常用技术与项目实践 |
| --- | --- |
| **编程** | `Python` `C` `JavaScript` `TypeScript` `SQL`<br>在码途里用 Python 记录算法每一步的状态，对照不同语言的写法。 |
| **应用 AI** | `LLM APIs` `llama.cpp` `GGUF`<br>在 CleanText 里用本地或云端模型润色文章，对照原文逐处看改动。 |
| **智能体** | `Agent Skills` `MCP` `Pydantic` `JSON Schema` `SQLite`<br>让 Alpha Mosaic 的智能体共享研究快照，用结构化记录帮 RecallForge 跨会话续学。 |
| **视觉** | `OpenCV` `YOLO` `Kalman` `IMM` `IDF1`<br>回放目标交错的片段，分别看编号能否接续、预测位置偏了多远。 |
| **边缘** | `K230` `CanMV` `Jetson Orin NX` `ARM64 Linux` `NVDEC` `TensorRT` `CUDA Graphs`<br>沿着两路视频的时间戳，分析采集、硬件解码和检测各自的耗时。 |
| **机器人** | `ROS 2 Jazzy` `DDS` `Gazebo Harmonic` `EKF` `SLAM Toolbox` `Nav2` `AMCL`<br>用双流回放研究消息时序，在团队仿真中探索定位与行间导航。 |
| **软件** | `React 19` `Vite` `Tauri 2` `Rust` `FastAPI` `Web Workers` `WebAssembly`<br>把同一份 Rust 解析器代码编译成桌面原生库和浏览器模块，供 CleanText 两端共用。 |
| **文档** | `Markdown AST` `OOXML` `DOCX` `OMML` `LaTeX` `OCR`<br>在 Markdown 和 Word 之间转换笔记，保留表格结构和可编辑公式。 |
| **数据** | `NumPy` `pandas` `OpenBB` `QuantStats` `PyPortfolioOpt`<br>按披露时间把 10-K 年报和行情对齐，比较不同策略的换手率、回撤和收益。 |
| **代码保护** | `JavaScript` `SHA-256`<br>码途发布时会混淆内部标识符，核对处理前后的评分结果，并为下载包提供校验值。我也在学习离线应用中的代码加密与密钥管理。 |
| **DevOps** | `Git` `GitHub Actions` `Docker` `pytest` `Vitest` `Playwright` `Ruff` `Pyright`<br>用 Shell 和 PowerShell 脚本串起回归测试、浏览器检查和跨平台构建。 |

## 探索方向

#### 我想做什么样的软件

- **人工智能应用** 写作时能逐处对照 AI 的修改建议，自己挑出想保留的部分。
- **智能体与多智能体系统** 多个智能体共用一份资料，各自提出解释，再一起找出分歧的来由。
- **软件系统与算法工程** 把笔记里的算法写成可以重复运行的实验，再移到实际设备上。

#### 实验里常遇到的问题

- **计算机视觉与智能感知** 目标被叶片挡住，重新出现时，怎么认出它还是原来的那个目标？
- **嵌入式系统与边缘智能** 哪些计算放在相机端完成更快，哪些交给主机更合适？
- **机器人与智能装备** 怎样把相机拍到变化、控制器发出指令和底盘开始动作的时刻对齐？

#### 接下来想探索的场景

- **智能驾驶与自主系统** 学习车辆如何融合多种传感器的信息，预判周围车辆和行人的运动。
- **智慧农业与精准农业** 结合农学所学，研究机器人怎样在作物行间选路，尽量让相机看清每株作物。
- **智能制造与工业自动化** 探索怎样利用机器视觉的在线检测结果，及时调整生产线上的设备。

## 学习与工程实践

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/learning-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/learning-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/learning-dark.svg">
  <img src="assets/profile/learning-light.svg" alt="探索问题、学习原理、设计方案、动手实验、构建系统、验证与迭代" width="100%">
</picture>

研究 Word 公式时，我先写了一段带分式的文字。把它导入再导出，还能单独改分子吗？带着这个问题去读文件格式规范，很快就能找到要看的部分。这段文字后来也成了回归测试的样例。

动手前，我先用几个例子写清楚软件应该怎么工作，再借助 AI 查资料、比较方案、补充测试。做实验时，把输入数据和评估方法放在一起。发布开源项目时，附上别人也能跑起来、改得动的例子。

## 其他项目

- [**RecallForge AI**](https://github.com/SiriZhao/recallforge-ai) · 把 PDF、课件和扫描件整理成模拟题和 Anki 卡片，复习时能找回原文所在的页码或幻灯片。[v0.6.0](https://github.com/SiriZhao/recallforge-ai/releases/tag/v0.6.0)
- [**Meridian Alpha**](https://github.com/SiriZhao/meridian-alpha) · 用 SQLite 保存模拟组合的账本，回看某次决策时，也能查到当天的行情与风险检查结果。

## 开源贡献

**CC Switch · 千问 Token Plan 额度查询** · [PR #11056](https://github.com/farion1231/cc-switch/pull/11056)

我平时用 CC Switch 管理几家模型服务，查千问套餐的余量却总要另开网页。[社区里也有人提过这个需求](https://github.com/farion1231/cc-switch/issues/7484)。我提交的改动把剩余额度和重置倒计时放到了供应商卡片上，卡片和系统托盘共用同一次额度查询。

如果第一次查询还没结束，用户就把密钥从 A 换成 B，又换回 A，卡片该显示哪次的结果？我给每次切换都标上版本号，让卡片能分清两次查询 A 的结果，显示最新的额度。

## 交流与合作

我期待参与应用 AI、软件系统、计算机视觉、嵌入式和机器人方向的科研合作与实习。如果你用过这里的项目，也欢迎聊聊你拿它做了什么，哪里还可以改进。

## GitHub 贡献

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
  <img src="assets/generated/activity-light.svg" alt="蓝色贪吃蛇沿着 Siri Zhao 过去一年的 GitHub 贡献日历移动，逐格收集青绿色的贡献方块" width="100%">
</picture>

[浏览公开仓库](https://github.com/SiriZhao?tab=repositories)

## 联系与交流

<p align="center">如果你也在琢磨相似的问题，欢迎来交流。</p>
<p align="center"><a href="https://github.com/SiriZhao">@SiriZhao</a> · <a href="https://github.com/SiriZhao/CleanText-Studio/discussions">CleanText 讨论</a> · <a href="#关于我">回到开头 ↑</a></p>
