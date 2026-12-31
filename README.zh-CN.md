<p align="right"><a href="README.md">English</a> · <strong>简体中文</strong> · <a href="https://sirizhao.github.io/zh/">个人网站 ↗</a></p>

<div>
<a href="https://sirizhao.github.io/zh/"><picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/hero-zh-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/hero-zh-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/hero-zh-dark.svg">
  <img src="assets/profile/hero-zh-light.svg" alt="Siri Zhao · 南京农业大学 2025 级本科生 · 机器人 / AI 智能体 / 软件开发" width="100%">
</picture></a>
</div>

<p align="center"><strong>本科生·持续学习者·跨学科探索者·开源贡献者</strong></p>

<p align="center"><a href="#代表项目">项目</a> · <a href="#01--pestmotion">科研</a> · <a href="#技术与工具">技术栈</a> · <a href="#开源贡献">开源贡献</a> · <a href="#探索方向">兴趣</a> · <a href="#交流与合作">联系</a></p>

## 关于我

我是 **Siri Zhao**，南京农业大学 **2025 级本科生**，主修**农学**，辅修**计算机科学与技术**。

最近我花时间最多的项目是 **PestMotion**，一台能在大豆田里自动巡检、用激光杀虫的机器人。我给它写跟踪和预测算法，研究害虫突然起跳或躲到叶片背后时，机器人怎么跟住它。

我也喜欢给自己做工具。比如，把实验笔记转成 Word 后，我还想接着改里面的公式，于是写了 **CleanText Studio**。学算法时，我想把程序倒回去几步，看清哪个变量先变了。这就成了 **CodeTrail** 里可以拖动的进度条。

## 代表项目

01 [**PestMotion**](#01--pestmotion) · 大豆除虫机器人 · [跳跃回放](https://sirizhao.github.io/zh/#jump)<br>
02 [**CleanText Studio**](#02--cleantext-studio) · 文档转换 · v3.5.0<br>
03 [**Alpha Mosaic**](#03--alpha-mosaic) · 智能体研究 · v0.8.0<br>
04 [**CodeTrail**](#04--codetrail) · 编程练习 · v2.2.0<br>
05 [**RecallForge Skill**](#05--recallforge-skill) · AI 辅导 · v3.0.0

### 01 · PestMotion

**智能大豆除虫机器人 · 本科科研**<br>第一阶段实机联调完成

我们以 **RoboMaster 步兵战车**为基础，开发了这台智能大豆除虫机器人。自动巡检时，相机拍到的害虫可能还停在叶片上。等画面传到主机、模型处理完，它已经跳到了半空。用激光杀虫时，这一小段时间就很关键。

<div>
<a href="https://sirizhao.github.io/zh/#jump"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-studio-zh-dark.png">
  <img src="assets/profile/pestmotion-studio-zh-light.png" alt="昆虫越过最高点开始下降。橙点是三个时刻的预测位置，右侧曲线记录它在画面里的高度变化。" width="100%">
</picture></a>
</div>

[看起跳和落地](https://sirizhao.github.io/zh/#jump) · [下载中文回放（MP4）](assets/profile/pestmotion-workbench-zh.mp4) · [试着调整预测时长](https://sirizhao.github.io/zh/#research)

蓝线是虫子走过的轨迹，橙点是模型预测的 50、100 和 250 毫秒后的位置。第二遍是四分之一速慢放。留意虫子开始下落的那几帧，每个空心圆标出 100 毫秒前预测的位置。它和同一时刻的蓝线相隔越近，预测就越准。

我负责 **NVIDIA Jetson Orin NX 主机**和**机器人仿真**。在主机上，我接入两路视频、部署模型、开发跟踪和预测算法，再和队友一起做实机联调。队友主要负责 YOLO 视觉、机械设计与制造，以及 RoboMaster 开发。接下来我也会参与 RoboMaster 的开发和联调。

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-zh-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/pestmotion-architecture-zh-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-zh-dark.svg">
  <img src="assets/profile/pestmotion-architecture-zh-light.svg" alt="基于 RoboMaster 步兵战车的智能大豆除虫机器人，具备自动巡检和激光杀虫能力。图中展示双路视觉、运动预测和机器人仿真。" width="100%">
</picture>

#### 算法 · 认准目标，预测下一步

两只虫子先后钻到一片叶子背后，过一会儿又从两边出来。它们可能从彼此身旁经过，也可能各自掉了头。[这两种走法](https://sirizhao.github.io/zh/#identity)在相机里看起来几乎一样。

我在仿真里调节两条轨迹的间距、采样频率和检测框的抖动幅度，用 IDF1 衡量跟踪器有没有把两只虫子认混。遇到编号互换的情况，我会把录像退回到出错前几帧，逐个检查检测框和轨迹是怎么配对的。

<details>
<summary>从检测框到预测位置</summary>

- 先用马氏距离排除相距太远的候选目标，再统一匹配剩下的检测框和轨迹，用卡尔曼滤波更新位置和速度。
- 我比较了匀速（CV）、匀加速（CA）和简化转弯（CTRV-lite）模型。交互多模型滤波器（IMM）会综合几种模型的估计，也可以根据目标的运动状态自动选择预测器。
- 刚转弯时，最近几帧最能反映方向的变化。直线运动时，多看几帧能减轻画面抖动的影响。多尺度预测器根据最近的误差，分别为每个目标、每段预测时长调整两者的权重。
- 做对照实验时，我让几种预测器同时读取同一段录像，比较预测偏差，再看实际位置有多少次落在各自给出的预测区间里。

</details>

#### 视觉 · 在 Jetson 上处理两路视频

全图能看出虫子在植株的什么位置，放大局部更容易看清小目标。实机联调时，K230 把两路 1080p 视频传到 Jetson。我把每帧的全图和局部一起送进模型，合并重复的检测框，再更新对应相机的轨迹。

<details>
<summary>两路视频怎么传，延迟怎么查</summary>

- Kendryte K230 运行 CanMV，通过 USB 发送 H.264 视频。主机也能通过 UART 接收检测结果，或通过 TCP、RTSP 读取网络视频。
- 在 Jetson 上，我用 NVDEC 解码两路视频，配合 TensorRT 和 CUDA Graphs 运行队友提供的 YOLO 模型。
- Windows 工作台可以并排回放两路录像。我按时间戳把原始画面和 JSONL 记录对上，用 OpenCV 检查检测框，分开看采集、传输、解码和推理各用了多久。

</details>

#### 机器人 · 先在仿真里跑一遍

我在 Gazebo 里搭建机器人仿真，用扩展卡尔曼滤波器融合车轮里程计和惯性测量数据，再用 SLAM Toolbox 建图、AMCL 定位、Nav2 导航。我也在栅格地图上用 A* 规划作物行间的巡检路线，测试遇到移动障碍时怎么绕行。

可以在[示例地图上挡住一条路](https://sirizhao.github.io/zh/#route)，看看去同一个地方，机器人要多走几格。

做仿真时，我还会故意让一路数据停一会儿。比如，一条预测给出的是 100 毫秒后的位置，如果传到规划模块已经花了 60 毫秒，留给机器人反应的时间就只剩 40 毫秒。我用 ROS 2 和 DDS 回放两路消息，对照收发时间，检查恢复后积压的旧数据会怎样影响判断。

下一步，我想把画面里的位置换算成目标相对车身的位置，接上 RoboMaster C 板和底盘控制系统，再试试一个具体的场景。叶片挡住视线时，机器人往旁边挪多远，才能重新看到目标？

### 02 · CleanText Studio

**文档转换与 AI 写作**　`v3.5.0 稳定版`

我常用 Markdown 记实验数据，交报告时还得换成 Word。最费时间的是重排表格、重敲公式。现在把笔记交给 CleanText，漏写的表格分隔线能自动补上，导出的分式也能在 Word 里直接改。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-35-conversion-zh-dark.png">
  <img src="assets/projects/cleantext-35-conversion-zh-light.png" alt="CleanText 中文版把 Markdown 实验笔记转成 Word，预览显示三组测量结果和叶面积的计算公式。" width="100%">
</picture>

桌面版和网页版都能在本机转换 Markdown、TXT 和 DOCX，一次可以放入 100 份文档，每份都有独立的草稿。常用的润色要求可以存进「指令工坊」。桌面版既能通过 llama.cpp 运行本地模型，也能调用云端 AI。

[下载 Windows、macOS 或 Linux 版](https://github.com/SiriZhao/CleanText-Studio/releases/tag/v3.5.0) · [打开 Web 工作台](https://sirizhao.github.io/CleanText-Studio/) · [源码](https://github.com/SiriZhao/CleanText-Studio)

<details>
<summary>桌面版、网页版、微信小程序和 Anna 版</summary>

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/projects/cleantext-ecosystem-zh-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/projects/cleantext-ecosystem-zh-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-ecosystem-zh-dark.svg">
  <img src="assets/projects/cleantext-ecosystem-zh-light.svg" alt="桌面版、网页版、微信小程序净文和 Anna 版的常用功能。" width="100%">
</picture>

- **净文 v2.0.0** 在微信里就能查看本地历史记录、导出 Word。[小程序码](assets/projects/cleantext-wechat-code.webp) · [功能一览](assets/projects/cleantext-wechat-features.webp) · [版本信息](assets/projects/cleantext-wechat-about.webp)
- **Anna 版** 通过 Executa 读写文件和调用模型，支持导入、整理和导出 DOCX，已提交应用商店审核。

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/projects/cleantext-architecture-zh-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/projects/cleantext-architecture-zh-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-architecture-zh-dark.svg">
  <img src="assets/projects/cleantext-architecture-zh-light.svg" alt="桌面版调用原生库，网页版加载 WebAssembly，两边共用 Rust 表格解析器。" width="100%">
</picture>

桌面版和网页版共用一套支持 12 种语言的 React 19 界面。桌面版由 Tauri 2 通过 JSON Lines 把任务交给 Python 子进程，再调用 Rust 原生库。网页版把这套 Rust 表格解析器编译成 WebAssembly，放进 Web Worker 里运行。

转换引擎把 Markdown 语法树和 Word 的 OMML 公式转成统一的文档结构。命令行工具 `cts` 和本地 MCP 服务 `cts-mcp` 都能调用它。我正在为 [v3.5.1](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/release/v3.5.1.zh-CN.md) 调整行内公式的排版，比如让 8 cm² 这样的数值留在原来的句子里。

[结构内核](https://github.com/SiriZhao/CleanText-Studio/blob/v3.5.0/docs/architecture/structure-core.md) · [CLI 与 MCP](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/AUTOMATION.md) · [Rust 源码](https://github.com/SiriZhao/CleanText-Studio/blob/v3.5.0/engine/src/lib.rs)

</details>

### 03 · Alpha Mosaic

**让几个 AI 智能体一起做量化研究**　`v0.8.0`

如果把英伟达拿掉，这套选股策略还能跑赢指数吗？我用 2015 至 2025 年的数据做了两次回测，第二次把英伟达从候选名单里拿掉，其他条件保持一致。

和标普 500 全收益指数相比，策略的年化净收益从**领先 0.56 个百分点**变成了**落后 0.28 个百分点**。

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-zh-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/projects/alpha-architecture-zh-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-zh-dark.svg">
  <img src="assets/projects/alpha-architecture-zh-light.svg" alt="6 个智能体技能通过 3 个 MCP 服务调用 28 个工具。剔除英伟达后，策略的年化净收益从领先指数 0.56 个百分点变为落后 0.28 个百分点。" width="100%">
</picture>

Alpha Mosaic 让几个智能体接力做这件事。一个跑回测，一个核对数据和交易成本，另一个换个假设再算一遍。它们用同一个实验编号就能找到彼此的结果。

[交互回测](https://sirizhao.github.io/alpha-mosaic/zh/#stress) · [实验方法与结果](https://github.com/SiriZhao/alpha-mosaic/blob/main/docs/reference/nvda-stress.md) · [源码](https://github.com/SiriZhao/alpha-mosaic) · [下载 v0.8.0](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.8.0)

<details>
<summary>怎样复现这两次回测</summary>

- 两次回测都覆盖 2,766 个交易日，单边交易成本设为 15 个基点，基准指数保持原样。
- 我把常用的研究步骤写成 6 个 Agent Skills，通过 3 个本地 MCP 服务调用 28 个工具。命令行和 MCP 共用同一个 `ApplicationService`，持仓、成交和费用的算法一致。
- 在 Codex、Claude Code 或 OpenCode 里拿到 `run_id`，就能查到当次使用的数据、截止日期、代码版本和费用设置。改好实验方案后，可以交给本地队列重跑。

[智能体工作流与 MCP 工具](https://github.com/SiriZhao/alpha-mosaic/blob/v0.8.0/docs/agent-suite.md)

</details>

### 04 · CodeTrail

**码途 · 在浏览器里学编程、练算法、做模拟卷**　`v2.2.0`

我学算法时，最有用的一步往往是把输入改一下，再把程序慢放一遍。码途把代码、运行结果和每一步的变量变化放在一起，也可以直接做题，按步骤看得分。

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/projects/codetrail-zh-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/projects/codetrail-zh-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-zh-dark.svg">
  <img src="assets/projects/codetrail-zh-light.svg" alt="把 7 插在 5 和 8 之间，12、9 和 8 依次右移一位。" width="100%">
</picture>

比如把 7 插到 5 和 8 之间，先后要挪动 12、9 和 8。即使最后的顺序写对了，把移动次数写成表长 5 也会丢分。点开下面的答卷，就能看到这 3 分扣在了哪一步。

[打开码途](https://sirizhao.github.io/code-trail/?lang=zh) · [试做这道插入题](https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?task=pen-dsa-insert) · [编程图解](https://sirizhao.github.io/code-trail/guides/) · [项目仓库](https://github.com/SiriZhao/code-trail)

<details>
<summary>看一份得了 7 分的答卷</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-written-zh-dark.png">
  <img src="assets/projects/codetrail-written-zh-light.png" alt="答卷得了 7 分。第二步填了表长 5，实际只要移动 3 个数。" width="100%">
</picture>

码途收录了 41 个科目、944 节课、3,064 道练习和 166 套模拟卷。中英文各有 18 篇图解和一份可打印的练习册。扫一下试卷上的二维码，就能打开对应语言的题目，接着上次的草稿做。交卷后，没拿满分的题会收进错题本。

</details>

<details>
<summary>看最短路演示，或写一个 Python 姓名牌程序</summary>

[这节最短路课](https://sirizhao.github.io/code-trail/?lang=zh#/courses/dsa-17)里，从 0 直接到 1 的费用是 9，经节点 2 中转只要 1 + 2。拖动进度条，就能看到程序在哪一步把 9 改成了 3。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-zh-dark.png">
  <img src="assets/projects/codetrail-zh-light.png" alt="推演到第 5 步，经节点 2 中转，到达节点 1 的费用从 9 降至 3。" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/codetrail-project-zh-dark.png">
  <img src="assets/projects/codetrail-project-zh-light.png" alt="Python 姓名牌程序旁边列出六组测试结果。" width="100%">
</picture>

我用 React 19、TypeScript 和 Vite 搭了这个工作台。12 套学习计划把课程和练习串起来。八种语言可以直接在浏览器里运行，包括用 xcc-wasm 编译的 C 和 WebAssembly 版 CPython。程序在 Web Worker 中运行，答题后能看到输出从哪个字符开始和预期不同。

[做一张姓名牌](https://sirizhao.github.io/code-trail/?lang=zh#/practice/project-python-badge) · [练习「最省的车票」](https://sirizhao.github.io/code-trail/?lang=zh#/practice/dsa-dijkstra) · [模拟卷目录](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md) · [练习册 (PDF)](https://sirizhao.github.io/code-trail/worksheets/zh.pdf) · [下载 v2.2.0](https://github.com/SiriZhao/code-trail/releases/tag/v2.2.0)

</details>

### 05 · RecallForge Skill

**帮我找出哪些知识点还需要再练**　`v3.0.0 正式发布` · `多平台兼容性验证完成`

看例题时每一步都懂，合上书却不知道从哪儿下笔。我希望 AI 先听我把思路讲完，再告诉我哪步出了问题。这是我做 RecallForge Skill 的初衷。

以[光合作用](https://github.com/SiriZhao/recallforge-skill/blob/main/evaluation/scenarios/biology-01.json)为例，它先根据讲义梳理知识点，分开讲光反应和暗反应，再出一道新题。答完后，它逐步给分，指出我从哪里开始想错了。隔几节课，那个知识点会换个问法再出现。

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/projects/recallforge-loop-zh-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/projects/recallforge-loop-zh-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/recallforge-loop-zh-dark.svg">
  <img src="assets/projects/recallforge-loop-zh-light.svg" alt="读完讲义独立做题，找出出错的步骤，隔几天换一道题再试。" width="100%">
</picture>

<details>
<summary>换个平台，怎么接着上次的进度学</summary>

我把课程组织、主动回忆和复习安排写成 Agent Skills。无论是点选答案还是直接打字，系统都会用同一种格式记录。JSON Schema 定义了学习进度、错题和复测时间，换会话后可以继续上次的练习，也能按学科和个人节奏调整安排。

我完成了跨模型适配和教学评测，用 12 个原创场景、15 项标准比较讲解、出题、分步评分和跨会话续学的表现。

[学习状态结构](https://github.com/SiriZhao/recallforge-skill/blob/main/schemas/learning_state.schema.json) · [系统架构](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/architecture.md)

</details>

[安装包](https://github.com/SiriZhao/recallforge-skill/releases/tag/v3.0.0) · [源码](https://github.com/SiriZhao/recallforge-skill) · [教学评测方法](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/teaching-evaluation.zh-CN.md)

## 技术与工具

| 方向 | 我用它做什么 |
| --- | --- |
| **视觉与跟踪** | `OpenCV` `YOLO` `Kalman` `IMM` `IDF1`<br>对照录像检查两只虫子交错时有没有认错目标，测量预测位置和实际位置的距离。 |
| **边缘计算** | `K230` `CanMV` `Jetson Orin NX` `ARM64 Linux` `NVDEC` `TensorRT` `CUDA Graphs`<br>在 Jetson 上接收两路视频，分别测量解码和模型推理的耗时。 |
| **机器人** | `ROS 2 Jazzy` `DDS` `Gazebo Harmonic` `EKF` `SLAM Toolbox` `Nav2` `AMCL`<br>在 Gazebo 里给机器人建图、定位，测试它能不能沿着作物行绕开障碍。 |
| **编程** | `Python` `C` `JavaScript` `TypeScript` `SQL`<br>在码途里记下算法每一步的变量值，方便回看和比较不同写法。 |
| **智能体** | `Agent Skills` `MCP` `Pydantic` `JSON Schema` `SQLite`<br>让几个智能体接着同一次回测往下做，也让 AI 助教记得上次讲到了哪里。 |
| **AI 应用** | `LLM APIs` `llama.cpp` `GGUF`<br>在 CleanText 里接入本地和云端模型，逐处对照润色前后的文字。 |
| **软件系统** | `React 19` `Vite` `Tauri 2` `Rust` `FastAPI` `Web Workers` `WebAssembly`<br>把同一套 Rust 代码分别编译给桌面版和浏览器用。 |
| **文档处理** | `Markdown AST` `OOXML` `DOCX` `OMML` `LaTeX` `OCR`<br>把笔记转成 Word，保留表格和能继续编辑的公式。 |
| **数据分析** | `NumPy` `pandas` `OpenBB` `QuantStats` `PyPortfolioOpt`<br>按发布日期把 10-K 年报和行情对齐，比较换手率、回撤和收益。 |
| **代码保护** | `JavaScript` `SHA-256`<br>码途发布时会混淆内部变量名。我会对照混淆前后的评分结果，给下载包附上校验值，也在学习离线应用的代码加密和密钥管理。 |
| **测试与发布** | `Git` `GitHub Actions` `Docker` `pytest` `Vitest` `Playwright` `Ruff` `Pyright`<br>用 Shell 和 PowerShell 跑回归测试，检查浏览器里的交互，在不同系统上打包发布。 |

## 探索方向

#### 我现在做的研究

- **计算机视觉与智能感知**　目标短暂消失后，怎样把新画面接回原来的轨迹。
- **嵌入式系统与边缘智能**　相机和 Jetson 怎么分配计算任务，能让机器人更早拿到结果。
- **机器人与智能装备**　把感知、预测和底盘动作放在同一条时间线上，找出机器人反应慢在哪一步。
- **智慧农业与精准农业**　大豆长得越来越密，叶片相互遮挡，机器人怎样才能更早发现害虫？

#### 做软件时我关心的事

- **人工智能应用**　写作和复习时，AI 在哪一步介入最有用。
- **智能体与多智能体系统**　让几个智能体分别尝试不同的解释，再用同一批数据比较结果。
- **软件系统与算法工程**　把算法从电脑移到实际设备上，比较速度、内存占用和预测误差。

#### 想进一步了解的应用

- **智能驾驶与自主系统**　我想学习如何结合相机和其他传感器的信息，预测行人和车辆的运动。
- **智能制造与工业自动化**　我对产线上的视觉检测很感兴趣，尤其是设备怎样根据检测结果调整动作。

## 我怎么做项目

写 CleanText 时，我用一个分式测试导出功能。每次导出后，我都在 Word 里点开公式，试着改一下分子。这样既能看排版，也能知道公式还能不能接着编辑。

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/learning-zh-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/learning-zh-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/learning-zh-dark.svg">
  <img src="assets/profile/learning-zh-light.svg" alt="写下分式，导出 Word，单独修改分子，再存成测试用例。" width="100%">
</picture>

我习惯先写下这样的例子，想清楚期望的结果，再查规范、写代码，也会请 AI 帮我对比方案、补充测试。把例子和运行方法放进仓库，下次改代码时我能再跑一遍，别人也能拿自己的数据来试。

## 其他项目

- [**RecallForge AI**](https://github.com/SiriZhao/recallforge-ai) · 把 PDF、课件和扫描件做成模拟题或 Anki 卡片，复习时可以翻回原文。[v0.6.0](https://github.com/SiriZhao/recallforge-ai/releases/tag/v0.6.0)
- [**Meridian Alpha**](https://github.com/SiriZhao/meridian-alpha) · 用 SQLite 记下模拟组合的每笔交易，方便回看当时的行情和风险检查结果。

## 开源贡献

**CC Switch · 千问 Token Plan 额度查询**　[PR #11056](https://github.com/farion1231/cc-switch/pull/11056)

以前用 CC Switch 时，我得另开一个页面才能看千问套餐还剩多少额度。[社区里也有人提过这个需求](https://github.com/farion1231/cc-switch/issues/7484)。我提交的改动把剩余额度和重置倒计时放到供应商卡片上，系统托盘也能直接用同一份查询结果。

这里有个容易漏掉的情况。连续切换几次密钥，最早发出的查询反而可能最后才返回。我给每次切换编了号，这样旧结果就不会盖掉新额度。

## GitHub 贡献

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
  <img src="assets/generated/activity-light.svg" alt="贪吃蛇沿着我过去一年的 GitHub 贡献日历移动。" width="100%">
</picture>

[浏览公开仓库](https://github.com/SiriZhao?tab=repositories)

## 交流与合作

我在寻找**具身智能、智能驾驶和 AI Agent** 方向的科研合作与实习。我想继续做机器人感知与控制、目标跟踪和轨迹预测，也对边缘设备上的模型部署和多智能体协作感兴趣。

如果你也在做机器人仿真、智能植保，或是给智能体开发工具，欢迎来聊聊你最近在试什么。[我的简历和联系方式](https://sirizhao.github.io/zh/#resume)

<p align="center"><a href="https://github.com/SiriZhao">@SiriZhao</a> · <a href="https://github.com/SiriZhao/CleanText-Studio/discussions">CleanText 讨论</a> · <a href="#关于我">回到开头 ↑</a></p>
