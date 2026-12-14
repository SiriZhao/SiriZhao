<p align="right"><strong>简体中文</strong> · <a href="README.en.md">English</a></p>

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/hero-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/hero-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/hero-dark.svg">
  <img src="assets/profile/hero-light.svg" alt="Siri Zhao · 南京农业大学 2025 级本科生 · 应用 AI、软件与机器人" width="100%">
</picture>

<p align="center"><strong>本科生·持续学习者·跨学科探索者·开源贡献者</strong></p>

<p align="center"><a href="#user-content-关于我">关于我</a> · <a href="#user-content-探索方向">方向</a> · <a href="#user-content-代表项目">项目</a> · <a href="#user-content-技术与工具">工具</a> · <a href="#user-content-学习与工程实践">实践</a> · <a href="#user-content-联系与交流">联系</a></p>

## 关于我

我是 **Siri Zhao**，南京农业大学 2025 级本科生，主修**农学**，辅修**计算机科学与技术**。

看田间录像时，我常常会盯着画面里一个移动的小点。它停下来，再动起来，机器人怎么知道那还是同一个目标？如果它突然转向，刚才的几帧又能告诉我们多少？

这些问题把我从农学课堂带到了计算机视觉和运动预测。课余时间，我也把学习中反复遇到的麻烦写成开源工具，从整理带公式的笔记，到在浏览器里跑通一段 C 程序。

## 探索方向

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/interests-dark.svg">
  <img src="assets/profile/interests-light.svg" alt="应用 AI 与多智能体系统、计算机视觉与边缘智能、智慧农业与自主机器人" width="100%">
</picture>

- 我用**软件系统、算法与应用 AI** 解决文档处理与学习中的问题，也在探索 AI 智能体如何分工、交换证据和共同完成研究。
- 我的研究聚焦**智慧农业与精准农业中的智能感知**，尤其是如何让嵌入式视觉端与边缘计算平台协同，为农业机器人提供连续的运动信息。
- 从田间到道路和工厂，我想继续了解**智能驾驶与自主系统**如何应对环境变化，以及智能制造中的机器人与工业自动化设备如何协作。

## 代表项目

01 [**CleanText Studio**](#user-content-01--cleantext-studio) 智能文档工作台 · v3.0.0 稳定版<br>
02 [**PestMotion**](#user-content-02--pestmotion) 农业机器人 · 第一阶段实机联调完成<br>
03 [**Alpha Mosaic**](#user-content-03--alpha-mosaic) 多智能体数据研究 · v0.3.0-rc1 预发布<br>
04 [**RecallForge Skill**](#user-content-04--recallforge-skill) 交互式学习 · v3.0.0 正式发布 · 多平台兼容性验证完成<br>
05 [**C·Path**](#user-content-05--cpath) 浏览器端 C 语言练习 · 已上线

### 01 · CleanText Studio

**本地优先的智能文档工作台** · `v3.0.0 稳定版`

从网页或 PDF 复制一段课程笔记，断行、列表层级和公式往往要重新整理。CleanText 识别文档结构，把原文和整理后的预览并排显示，可在 Markdown、TXT 和 DOCX 之间转换。桌面端还能把识别出的公式导出为可编辑的 Word 公式。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-v3-cleanup-dark.png">
  <img src="assets/projects/cleantext-v3-cleanup-light.png" alt="CleanText Studio v3.0.0 Web 工作台处理叶面积测量笔记，左侧为 Markdown，右侧为带公式的预览" width="100%">
</picture>

我把常用的改写要求存进**指令工坊**，在 **AI 写作**中反复使用。桌面版可以通过 llama.cpp 运行本地 GGUF 模型，也能接入自选的云端 AI 服务。

[下载 Windows、macOS 或 Linux 版](https://github.com/SiriZhao/CleanText-Studio/releases/tag/v3.0.0) · [打开 Web 工作台](https://sirizhao.github.io/CleanText-Studio/) · [源码](https://github.com/SiriZhao/CleanText-Studio)

<details>
<summary>四种产品形态与桌面架构</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-ecosystem-dark.svg">
  <img src="assets/projects/cleantext-ecosystem-light.svg" alt="CleanText Studio 产品家族，涵盖桌面应用、Web、微信小程序净文与 Anna Edition" width="100%">
</picture>

- **Desktop 与 Web** 共享 React 19 界面。桌面端通过 Tauri 2 的 Rust 宿主，以 JSON Lines 连接 Python 引擎进程（sidecar）。Web 端在浏览器的 Web Worker 中运行 TypeScript 清理与转换逻辑。
- **微信小程序「净文」v2.0.0** 支持手机端文本整理、本地历史记录和 Word 导出。[查看小程序码](assets/projects/cleantext-wechat-code.webp) · [功能一览](assets/projects/cleantext-wechat-features.webp)
- **Anna Edition** 通过 Executa 接入 Anna 的文件与模型服务，支持 DOCX 导入、结构整理与导出。此版本已提交应用商店审核。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-architecture-dark.svg">
  <img src="assets/projects/cleantext-architecture-light.svg" alt="桌面端的 React 19 与 Tauri 2 连接 Python sidecar，由文档引擎处理结构，写作功能连接本地模型或云端 API" width="100%">
</picture>

[技术架构](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/ARCHITECTURE.md) · [净文版本信息](assets/projects/cleantext-wechat-about.webp)

</details>

### 02 · PestMotion

**本科科研 · 农业机器人的运动感知与短时预测** · `第一阶段实机联调完成`

害虫爬行、停驻、转向时，检测框也会随画面抖动。我在 PestMotion（PM）中研究如何从逐帧的 YOLO 检测结果中持续跟踪多个目标，估计它们的位置与速度，再预测短时间内的运动轨迹。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-studio-dark.png">
  <img src="assets/profile/pestmotion-studio-light.png" alt="PestMotion Studio 公开视频回放，第 480 帧的四条目标轨迹、预测表与运行测量" width="100%">
</picture>

这段实验回放使用通用 COCO 检测器。工作台把目标编号、轨迹、预测结果和运行时延放在同一时间轴上，方便逐帧定位偏差。

[观看 12 秒工作台回放（MP4）](assets/profile/pestmotion-workbench.mp4) · `Kendryte K230 / CanMV` · `NVIDIA Jetson Orin NX`

<details>
<summary>从边缘视觉到机器人规划接口</summary>

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/pestmotion-architecture-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-dark.svg">
  <img src="assets/profile/pestmotion-architecture-light.svg" alt="PestMotion 研究示意图，视觉端输出检测帧，算法估计轨迹，机器人方向研究规划接口与覆盖仿真。" width="100%">
</picture>

- **感知与通信** K230 / CanMV 视觉端通过串口与主机交换观测数据。面向 Jetson Orin NX 边缘平台，我在研究视觉采集、计算和回放之间的任务分配。
- **运动建模** 通过数据关联和 Kalman 滤波估计目标状态，在同一段回放中比较匀速（CV）、匀加速（CA）、转弯（CTRV-lite）和交互多模型（IMM）预测，评估自适应模型选择在运动切换时的表现。
- **系统集成** 我正在研究如何向机器人规划模块提供轨迹信息，下一步想把图像坐标与空间感知联系起来，探索多机器人协同与自主作业。

</details>

### 03 · Alpha Mosaic

**面向 AI 智能体的数据与量化研究系统** · `v0.3.0-rc1 预发布`

一份研究报告里的风险指标从哪里来？换一批输入，能否重做同一次分析？我用 Alpha Mosaic 把数据来源、计算过程和多智能体的研究结论放进同一份可复现的记录。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-dark.svg">
  <img src="assets/projects/alpha-architecture-light.svg" alt="Agent Skills 通过 MCP 调用统一应用服务，将外部智能体的结构化证据与确定性因子和风险计算汇入研究报告" width="100%">
</picture>

Agent Skills 通过 MCP 调用研究工具。外部智能体适配器收集结构化证据，确定性代码计算因子与风险指标。已有案例涵盖了 OpenBB 数据获取、QuantStats 风险分析和 PyPortfolioOpt 最小波动组合实验。

[源码](https://github.com/SiriZhao/alpha-mosaic) · [预发布版本](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.3.0-rc1) · [该版本架构](https://github.com/SiriZhao/alpha-mosaic/blob/v0.3.0-rc1/ARCHITECTURE.md)

### 04 · RecallForge Skill

**基于 Agent Skills 的跨平台交互式学习系统** · `v3.0.0 正式发布` · `多平台兼容性验证完成`

复习时，读懂一道题的解答和隔天能独立做出来，是两种不同的体验。我把这个间隔写进了 RecallForge Skill（RFS）。它根据课件和笔记建立知识地图，分模块讲解，再用原创题引导主动回忆。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/recallforge-loop-dark.svg">
  <img src="assets/projects/recallforge-loop-light.svg" alt="按知识地图学习，主动回忆，分步评分，根据薄弱点滚动复测，并保存状态供下一次学习使用" width="100%">
</picture>

回答出错时，RFS 会指出最先出错的一步，给出分步评分，再把薄弱点编进后续的变式题。学习策略可以按学科和时间调整，进度快照支持跨会话续学。我也完成了教学流程评测，重点考察评分一致性、错题复测与状态恢复，并为不同模型设计了通用的教学规则。

[安装包](https://github.com/SiriZhao/recallforge-skill/releases/tag/v3.0.0) · [源码](https://github.com/SiriZhao/recallforge-skill) · [教学评测方法](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/teaching-evaluation.zh-CN.md)

### 05 · C·Path

**Learn C by Doing · 浏览器端交互式 C 语言学习工作台** · `GitHub Pages 在线体验`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-dark.svg">
  <img src="assets/projects/cpath-light.svg" alt="C·Path 的两数求和练习，输入 13 和 29，输出 42。共 48 道原创练习、240 个本地测试" width="100%">
</picture>

学 C 时，我想把题目、编辑器和运行结果放在一起。C·Path 无需安装，打开就能沿着知识主题选题、写代码、输入数据并运行，浏览器会保存草稿、练习进度和学习记录。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-practice-dark.png">
  <img src="assets/projects/cpath-practice-light.png" alt="C·Path 在线练习工作台，两个整数求和的 C 程序、标准输入、输出 42 和本地测试通过状态" width="100%">
</picture>

**48 道完整原创练习，240 个本地测试。** Sandrun/xcc 在 iframe 和 Web Worker 沙箱中编译、执行 C 程序，显示标准输入输出、编译诊断和逐项测试反馈。

[立即练习](https://sirizhao.github.io/c-path/) · [试试两数求和](https://sirizhao.github.io/c-path/#/practice/orig-sum-two-integers) · [源码](https://github.com/SiriZhao/c-path)

<details>
<summary>学习路线与深浅色界面</summary>

从表达式和循环，到数组、函数与指针，练习按主题组织。React 19、TypeScript 与 Vite 构建的响应式界面支持浅色和深色主题。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cpath-home-dark.png">
  <img src="assets/projects/cpath-home-light.png" alt="C·Path 学习首页，包含学习路线、题库和练习入口" width="100%">
</picture>

[浅色界面](assets/projects/cpath-home-light.png) · [深色界面](assets/projects/cpath-home-dark.png)

</details>

## 技术与工具

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/toolkit-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/toolkit-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/toolkit-dark.svg">
  <img src="assets/profile/toolkit-light.svg" alt="编程与计算机基础、AI 与智能体、视觉算法、嵌入式与边缘计算、机器人、软件与 Web、研究数据、测试与持续集成" width="100%">
</picture>

我常用 Python 做数据分析和回放实验，用 C 学习内存与程序执行，用 TypeScript 把算法和学习工具做成可以交互的界面。

## 学习与工程实践

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/profile/learning-mobile-dark.svg">
  <source media="(max-width: 620px)" srcset="assets/profile/learning-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/learning-dark.svg">
  <img src="assets/profile/learning-light.svg" alt="探索问题、学习原理、设计方案、动手实验、构建系统、验证与迭代" width="100%">
</picture>

预测轨迹在转弯处偏离时，我会先回到出错的几帧，读模型的运动假设，再用相同的输入比较不同算法。一个能重复观察的现象，往往就是下一项实验的起点。

做软件时，我先把期望行为写成规格和例子，借助 AI 梳理资料、推敲设计和补充测试。等例子变成可以反复运行的回归测试，再把代码、用法和实验记录一起分享出来。

## 其他项目

- [**RecallForge AI**](https://github.com/SiriZhao/recallforge-ai) 独立的课程复习工作台，支持 OCR、资料溯源、主动回忆、模拟考试与 Anki 导出。[v0.6.0](https://github.com/SiriZhao/recallforge-ai/releases/tag/v0.6.0)
- [**Meridian Alpha**](https://github.com/SiriZhao/meridian-alpha) 把结构化研究、风险检查和 SQLite 模拟账本放进同一套组合决策工作流，便于回看每一步的依据。

## 开源与协作

我喜欢从具体的使用场景开始交流。比如一份排版棘手的文档，或一道值得换种方式讲解的习题。欢迎在项目里提 Issue、改进文档或贡献代码。我也期待参与应用 AI、机器人、嵌入式系统和智慧农业方向的科研合作与实习。

## GitHub 活动

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
  <img src="assets/generated/activity-light.svg" alt="按最近推送日期排列的三个公开原创仓库，时间采用 UTC" width="100%">
</picture>

[浏览公开仓库](https://github.com/SiriZhao?tab=repositories) · [活动图更新记录](https://github.com/SiriZhao/SiriZhao/actions/workflows/activity.yml)

## 联系与交流

<p align="center">如果你也在研究怎样让机器读懂田间的变化，欢迎来聊聊。</p>
<p align="center"><a href="https://github.com/SiriZhao">@SiriZhao</a> · <a href="https://github.com/SiriZhao/CleanText-Studio/discussions">项目讨论</a> · <a href="#user-content-关于我">回到开头 ↑</a></p>
