<p align="right"><strong>简体中文</strong> · <a href="README.en.md">English</a></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/profile/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/profile/hero-light.svg">
    <img src="assets/profile/hero-light.svg" alt="Siri Zhao — 本科生 · 持续学习者 · 开源贡献者；软件工程、人工智能与智能系统" width="1200">
  </picture>
</p>

**Siri Zhao** — 本科生 · 持续学习者 · 开源贡献者

`软件工程` · `人工智能与 Agent 系统` · `计算机视觉` · `嵌入式与边缘计算` · `智能机器人`

<p align="center"><a href="#关于我">关于我</a> · <a href="#技术栈">技术栈</a> · <a href="#代表项目">代表项目</a> · <a href="#更多项目与学习实践">更多项目</a> · <a href="#工程方法">工程方法</a> · <a href="#研究方向">研究方向</a> · <a href="#开源与协作">开源协作</a> · <a href="#github-活动">活动</a> · <a href="#联系与链接">联系</a></p>

## 关于我

我是**南京农业大学 2025 级本科生**，主修**农学（Agronomy）**，辅修**计算机科学与技术**。

我的学习路径从交叉学科的真实问题出发：课程与科研中的文档处理、期末复习、农业机器人感知、量化研究流程，先后变成了可以运行、可以验证、可以持续维护的开源软件。我习惯把一个想法从需求说明推进到架构设计、模块实现、测试、打包与发布，并把验证记录写进文档，让他人能够检查与扩展。

四个代表项目串成一条主线：**CleanText Studio** 已经长成一个核心、四种形态的产品生态（Desktop / Web / 微信小程序「净文」/ Anna Edition），体现完整软件产品与工程系统的构建；**PestMotion** 完成软硬件联调与实机验收，体现算法研究、计算机视觉与嵌入式协同；**Alpha Mosaic** 体现 Agent 原生架构与多 Agent 研究工作流；**RecallForge Skill** 已在豆包办公等真实宿主装载测试，体现对 Agent Skill、人机交互与真实学习需求的理解。它们共享同一种方法：先做出可用原型，用真实实验与测试记录支撑每一次发布。

## 技术栈

按技术领域汇总，覆盖代表项目与其他公开项目中实际使用的技术。**即将发布**指已完成候选验证、正在收尾的版本；**研究中 / 计划**指正在学习、验证或规划的方向。

| 技术领域 | 技术、框架与方法 | 主要应用方向 |
| --- | --- | --- |
| 编程语言 | Python（主力）· C · JavaScript / TypeScript · SQL · Shell / PowerShell · HTML / CSS | 软件工程、算法、题库与自动化 |
| Web 前端 | React 19 · Vite · TypeScript · Web Workers · LocalStorage · Radix UI · CodeMirror 6 · KaTeX | C·Path、RecallForge AI、CleanText Web 与 v3.0 新前端 |
| 桌面应用 | PySide6 / Qt · Tauri 2（v3.0 即将发布）· Rust 壳层 · PyInstaller · Inno Setup | CleanText 桌面端、RecallForge AI Windows 包 |
| 移动端与小程序 | 微信小程序原生框架（TypeScript + WXML / WXSS）· Vitest · ESLint / Prettier · 深色模式与主题配置 · Word 导出 · 本地历史记录 | 净文 v2.0.0（CleanText 子产品） |
| 后端与服务 | FastAPI · REST API · 异步任务 · 进程间通信（sidecar 协议）· 子进程管理与隔离 | RecallForge AI、CleanText v3 引擎、Alpha Mosaic worker |
| 数据存储与处理 | SQLite · Pydantic 数据契约 · JSON / JSONL / NDJSON · NumPy · Pandas | 模拟账本、任务存储、因子与数据处理 |
| 文档处理 | Markdown AST · DOCX / OOXML · OMML 公式 · LaTeX 解析 · mammoth / turndown / docx · OCR（RapidOCR / Tesseract） | CleanText 转换引擎、RecallForge 资料解析 |
| 人工智能 | LLM API 集成（BYOK）· llama.cpp 本地推理 · Qwen3.5 GGUF 量化模型 · 结构化输出 · 提示工程 · 敏感信息扫描 | CleanText AI 写作、RecallForge 内容生成 |
| Agent 系统与宿主生态 | MCP（stdio / Streamable HTTP）· Agent Skills · 工具调用 · 多 Agent 编排 · 外部 Agent 适配器 · Anna Executa / JSON-RPC 宿主集成 · 豆包办公 Skill 装载实践 · 证据溯源与评估 | Alpha Mosaic、RecallForge Skill、CleanText Anna Edition、Meridian Alpha |
| 计算机视觉 | OpenCV · YOLO 检测接入 · 多目标跟踪 · 全局数据关联与身份管理 | PestMotion（私有科研） |
| 数学与算法 | Kalman 滤波（Joseph 形式）· Mahalanobis 门限 · CV / CA / CTRV-lite · IMM · 自适应模型选择 · 影子评估 | 运动状态估计与短时预测研究 |
| 嵌入式与边缘计算 | Kendryte K230 / CanMV · Jetson Orin NX · ARM64 / Ubuntu · UART / USB / TCP / RTSP · CUDA / TensorRT（部署环境） | 端侧视觉接入；K230 实机联调已完成，v1.0.5 硬件验收待复核 |
| 机器人与自动化 | 坐标转换与空间映射（研究中）· 观察式规划建议 · RoboMaster C 板集成（团队）· ROS 2 / 导航（计划） | 农业机器人系统集成研究 |
| 量化与数据研究 | OpenBB · QuantStats · PyPortfolioOpt · TradingAgents 适配 · Danelfin / LEAN（未配置 / 受阻）· 因子研究 · 回测诊断 | Alpha Mosaic、Meridian Alpha |
| 测试与质量保障 | pytest · Vitest · Playwright · ruff · mypy / Pyright · 回归与覆盖率门槛 · pip-audit · SBOM | 全部公开项目 CI |
| DevOps 与部署 | Git / GitHub Actions · Docker · WSL2 · Linux · GitHub Pages · 跨平台打包 · Release 工程 | 自动化发布与静态部署 |
| 产品与交互设计 | 四形态产品生态与规则同步 · UI/UX 迭代 · 12 语言国际化（含 RTL）· 深浅主题 · 跨平台宿主适配 | CleanText、RecallForge Skill |

## 代表项目

| # | 项目 | 一句话定位 | 状态 |
| --- | --- | --- | --- |
| 01 | [CleanText Studio](#01--cleantext-studio) | 本地优先的智能文本与文档工作台，一个核心四种形态 | 公开 · 四形态产品生态 · v3.0.0 即将发布 |
| 02 | [PestMotion](#02--pestmotion--农业机器人科研系统) | 农业机器人运动智能科研系统 | 本科科研 · 已完成软硬件联调与实机验收 · 源码暂不公开 |
| 03 | [Alpha Mosaic](#03--alpha-mosaic) | Agent 原生量化研究枢纽 | 公开 · v0.3.0-rc1 预发布 |
| 04 | [RecallForge Skill](#04--recallforge-skill) | 面向 AI 宿主的交互式学习 Skill | 公开 · v3.0.0 已发布 · 豆包办公已装载测试 |

### 01 / CleanText Studio

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-v3-cleanup-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/cleantext-v3-cleanup-light.png">
  <img src="assets/projects/cleantext-v3-cleanup-light.png" alt="CleanText Studio v3.0.0 中文文本清理工作台：真实田间调查 Markdown 的源文档与结构化预览，公式正常渲染" width="880">
</picture>

**本地优先的智能文本与文档工作台：一个核心，四种形态。** Desktop、Web、微信小程序「净文」与 Anna Edition 共享同一套清理与结构规范，各自运行在平台原生运行时上：桌面端处理长文档与 Word 排版，Web 端免安装即开即用，小程序覆盖移动端随手整理，Anna Edition 把同一核心带进宿主生态。当前稳定版为 **v2.5.5-r1**；下一代 **v3.0.0 即将发布**，候选验证已全部通过，正在做发布收尾。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-ecosystem-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/cleantext-ecosystem-light.svg">
  <img src="assets/projects/cleantext-ecosystem-light.svg" alt="CleanText Studio 产品生态：桌面、Web、微信小程序净文与 Anna Edition 共享同一清理与结构规范，规则同步脚本保持小程序与桌面端一致" width="1200">
</picture>

- **结构感知转换**：解析 Markdown / HTML / DOCX 为统一文档树，保留标题、列表、链接、代码、表格与受支持公式；桌面端可将识别出的 LaTeX / OMML 公式导出为可编辑 Word 公式。
- **确定性 Agent-ready Markdown**：识别编号步骤、保留代码块与路径，不调用任何模型，输出可复现。
- **本地优先处理**：Web 端在浏览器 Worker 内本地处理单文件（≤20 MiB），小程序全程设备本地处理；清理与转换流程不上传文件内容。
- **可选 AI 精修（BYOK）**：配置自己的提供商与密钥，选中文本、检查请求、确认后才发送；密钥存入系统凭据库。
- **产品工程**：12 种界面语言（含 RTL 阿拉伯语）、浅 / 深 / 跟随系统主题、诊断与导出审查流程。

#### v3.0.0 即将发布

v3.0.0 是 CleanText 的下一代交互与引擎版本，候选构建已完成全部核心验证：

- **新前端与桌面壳**：React 19 + Radix UI + CodeMirror 6 + KaTeX，Tauri 2（Rust）桌面壳；Python 引擎以 sidecar 进程通过协议 v1 提供健康检查、清理与转换服务。
- **本地模型推理**：集成固定版本的 llama.cpp 运行时，模型目录提供 Qwen3.5-2B / 4B 的 Q4_K_M GGUF 量化模型，按硬件检测推荐 Lite / Standard 档位；云端 BYOK 提供商保留。
- **AI 写作与指令工坊**：写作任务控制、指令资产库、场景模板与工作流视图；12 个语言目录完成交互键审计。
- **候选验证记录**：Web 生产构建通过；50 个 Vitest 测试、15 个 Chromium E2E 用例通过；Python 回归覆盖率 91.47%；打包 sidecar 的健康检查、清理与转换链路通过；桌面构建与便携 Windows 候选包（应用 + 引擎 + 运行时，920 个条目）直接运行验证通过。发布收尾项：MSI / NSIS 安装包与原生窗口高缩放检查正在推进。

以下截图来自运行中的 v3.0.0 候选 Web 工作台（Chromium 真实采集，中文界面）：

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-v3-prompt-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/cleantext-v3-prompt-light.png">
  <img src="assets/projects/cleantext-v3-prompt-light.png" alt="CleanText Studio v3.0.0 指令工坊：指令资产库、结构化区块编辑与场景模板（中文界面）" width="880">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-v3-writing-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/cleantext-v3-writing-light.png">
  <img src="assets/projects/cleantext-v3-writing-light.png" alt="CleanText Studio v3.0.0 AI 写作工作台：任务控制与源 / 结果双栏（中文界面）" width="880">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-v3-conversion-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/cleantext-v3-conversion-light.png">
  <img src="assets/projects/cleantext-v3-conversion-light.png" alt="CleanText Studio v3.0.0 格式转换：保真转换预设、文件队列与公式预览（中文界面）" width="880">
</picture>

#### 微信小程序「净文」v2.0.0

**净文**是 CleanText Studio 的微信小程序子产品（v2.0.0），把同一套清理规范带到移动端：Markdown 格式清理、PDF 异常断行修复、标题与列表结构识别、表格结构保护、标点与间距整理、数理公式保护、Word 文档导出、长文本编辑、本地历史记录，全程设备本地处理，无需注册登录。TypeScript + 原生 WXML / WXSS 实现，7 个页面、4 个标签页，支持深色模式；`sync-cleaning-spec` 脚本把桌面端清理规则同步为小程序适配器并做一致性校验，保证两端行为一致。

<p align="center">
  <img src="assets/projects/cleantext-wechat-about.webp" alt="净文小程序关于页：v2.0.0、产品定位、桌面端推荐与开源维护者信息" width="300">
  <img src="assets/projects/cleantext-wechat-features.webp" alt="净文小程序核心功能清单与隐私说明：十项功能、全程本地处理、备案号" width="300">
</p>

<p align="center">
  <img src="assets/projects/cleantext-wechat-code.webp" alt="净文微信小程序码（官方原图，可直接扫描）" width="220">
</p>

<p align="center"><strong>微信扫码体验「净文」</strong> · 移动端快速整理，复杂长文档推荐桌面端</p>

#### Anna Edition（已提交审核 / Submitted for Review）

Anna Edition 把 CleanText 核心接入 Anna 宿主生态：Executa 运行时与 JSON-RPC 桥接、采样、APS Files DOCX 导入导出（哈希校验）、Schema 4 SPA 接线，并围绕宿主契约做更严格校验。当前状态为**已提交审核**，等待宿主应用商店审核结果；它是 CleanText 核心在宿主生态中的第四种产品形态。

#### 架构：确定性引擎 + 可选 AI 层

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/cleantext-architecture-light.svg">
  <img src="assets/projects/cleantext-architecture-light.svg" alt="CleanText Studio 架构：确定性文档引擎与可选 AI 层互补，桌面与 Web 双客户端" width="1200">
</picture>

**为什么传统算法与大模型同时存在**：确定性引擎负责结构解析、精确转换与可复现输出——这些任务要求每个符号都可解释、可回归测试；LLM 负责语义理解、写作、改写与指令生成——这些任务没有唯一正确答案。两者在架构上互补：AI 建议经过用户审查后进入文档树，结构引擎始终掌握最终输出。

**我的贡献**：个人项目。负责产品定义、架构设计、实现指导、测试与发布维护；AI 编程 Agent 参与实现，需求、架构决策、代码审查与验收由我完成（见[工程方法](#工程方法)）。

`Python 3.12` · `PySide6 / Qt` · `Tauri 2 / React 19` · `TypeScript / Vite / Web Workers` · `微信小程序原生` · `Markdown AST / OOXML / OMML` · `pytest / Vitest / Playwright`

[源码仓库](https://github.com/SiriZhao/CleanText-Studio) · [在线 Web 工作台](https://sirizhao.github.io/CleanText-Studio/) · [稳定版 v2.5.5-r1](https://github.com/SiriZhao/CleanText-Studio/releases/latest) · [用户指南](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/USER_GUIDE.md) · [架构文档](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/ARCHITECTURE.md) · [MIT License](https://github.com/SiriZhao/CleanText-Studio/blob/main/LICENSE)

### 02 / PestMotion — 农业机器人科研系统

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile/pestmotion-architecture-light.svg">
  <img src="assets/profile/pestmotion-architecture-light.svg" alt="PestMotion 科研系统概览：视觉与边缘感知、运动智能、机器人集成三层；实线为已实现并完成实机验证，虚线为研究中或团队边界" width="1200">
</picture>

**本科科研项目 · v1.0.5 软件版本已完成发布同步 · 硬件验收仍待现场复核 · 源码仓库保持私有。** PestMotion 是面向智慧农业机器人（SRT）场景的运动智能研究系统，把外部检测流与 K230 UART v1.1 报告转换为带溯源的类型化 `DetectionFrame`，再串联多目标跟踪、图像坐标运动状态估计、短时运动预测、回放诊断与观察式规划建议。它覆盖"感知 → 估计 → 预测 → 规划接口 → 机器人协同"的完整科研工程链路，软件侧已完成 v1.0.5 发布同步与历史分支整理，K230、Jetson 和长期稳定性等硬件验收状态继续按证据记录为待复核。

**研究与工程实践**：我负责机器视觉数据接入与契约、检测标准化、跟踪与预测算法、可视化与实验系统、观察式规划路径，以及 K230 视觉端与主机工作台的联调验收；YOLO 模型训练与数据集、机械结构、硬件电路与底盘控制由团队协同完成。

**Motion Intelligence — 算法工程**

- 多目标身份管理：Kalman 滤波（Joseph 形式协方差更新）、Mahalanobis 距离门限、全局数据关联。
- 多模型运动预测：CV / CA / 加速度补偿 / CTRV-lite / IMM；自适应与场地自适应模型选择、影子评估与基线比较。
- 为什么需要状态估计：检测框逐帧抖动且可能丢失，直接差分得到的"速度"不可用；滤波估计在观测噪声与缺帧下维持一致的运动状态。为什么需要多模型：害虫爬行、停驻、转向对应不同运动模式，单一模型会在模式切换处系统性偏差，因此用模型选择与影子评估让复杂候选在不成熟时保持旁路。
- 算法输出转化为结构化数据（轨迹、诊断、规划建议），供其他系统消费；通过版本化 JSONL 回放、故障注入与三轨分离基准（解码器 / 全管线 / 回放 I/O）定位问题。

**Vision — 计算机视觉与边缘感知**

YOLO 检测接入与标准化、OpenCV 图像处理、K230 / CanMV 视觉端 UART v1.1 数据接入、USB 与 LAN/RTSP/TCP 工作流。实机验收在 CanMV K230（01Studio-1G，固件 v1.8-0）上完成：串口链路采集 100 张 JPEG、IP102 检测器在端侧 CPU 处理 21 张实机帧、连续 30 分钟稳定性运行并自动恢复；部署平台为 NVIDIA Jetson Orin NX 16GB（ARM64 / Ubuntu），CUDA 与 TensorRT 作为部署环境与推理运行时使用。

**Robotics — 系统集成研究（研究中 / 计划）**

图像坐标到机器人空间的映射、ROS 2 数据接口、RoboMaster C 板相关集成、底盘与自主巡检、未来空间感知与导航，是下一阶段的研究与规划方向，图中以虚线表示；机械与电子部分为团队职责。

**系统实现与实验验证**

- 真实实验记录：1735 帧田间视频全管线回放，1106 次检测、2778 条有效预测，吞吐 10.16 fps、平均推理 45.3 ms，实验状态 COMPLETE，叠加视频与轨迹 CSV 完整导出。
- `STABLE_CV`（传统跟踪器 + CV 预测）为安全默认；Robust / IMM / Adaptive 等高级配置保持显式研究或影子选择。
- 主机端 Windows 软件与 K230 实机链路均已验证；系统专注感知、估计与预测，执行器控制由机器人平台负责。
- 涉及潜在知识产权，公开内容以已授权部分为限，私有源码、内部参数与实验数据保留在科研工作区。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-studio-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile/pestmotion-studio-light.png">
  <img src="assets/profile/pestmotion-studio-light.png" alt="PestMotion Studio 真实实验回放：第 480 帧 4 个跟踪目标、目标分析面板的预测表与运行测量吞吐 / 时延" width="880">
</picture>

<sub>PestMotion Studio 真实实验回放（1920×1080 采集）：同一帧 4 个跟踪目标、图像坐标运动状态、多模型预测表与运行测量。公开回放使用通用 COCO 检测器（类别表不含害虫，故面板类别名为通用类别），害虫专用权重保留在科研工作区；演示关闭详细标签图层，仅保留 Track ID。</sub>

<img src="assets/profile/pestmotion-workbench.gif" alt="PestMotion Studio 工作台动态演示：回放过程中跟踪目标从 1 个增长到 4 个，预测表与运行测量实时刷新" width="880">

<sub>12 秒工作台动态演示（真实回放录屏）：跟踪目标随画面增长，目标分析面板与运行测量逐帧刷新。[下载 MP4 版本](assets/profile/pestmotion-workbench.mp4)。</sub>

`Python` · `OpenCV` · `Kalman / IMM` · `UART / USB / TCP / RTSP` · `K230 / Jetson Orin NX` · `回放与实验评估`

`本科科研项目` · `源码暂不公开` · `已完成软硬件联调与实机验收`

### 03 / Alpha Mosaic

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/alpha-architecture-light.svg">
  <img src="assets/projects/alpha-architecture-light.svg" alt="Alpha Mosaic Agent 原生架构：宿主与 Skills 经 MCP 进入单一 ApplicationService，外部 Agent 基础层监督适配器、NDJSON 事件与任务存储，研究引擎产出证据报告" width="1200">
</picture>

**Agent 原生量化研究枢纽（Agent-native Quantitative Research Hub）。** 它把优秀的开源数据与量化研究框架组织进统一的研究架构：证据采集与溯源、确定性因子、多 Agent 协作、外部 Agent 集成、可复现研究流程与可审计报告。当前为 **v0.3.0-rc1 预发布**（2026-12-03）。它是研究基础设施，专注证据与可复现流程，不含券商接口与订单路径。

- **单一编排边界**：`ApplicationService` 是唯一编排权威；域契约不导入 CLI / MCP / 提供商内部；Pydantic 契约携带来源、时间戳、货币、数据质量与 PIT 守卫。
- **External Agent Foundation**：适配器契约与注册表（版本绑定发现）、Worker 监督器（固定命令、`shell=False`、发行版白名单、输出与时限、脱敏、进程组终止）、NDJSON v1 事件解析（序列、工具证据、来源、缺失引用）、SQLite 任务存储（幂等键、重启 `INTERRUPTED` 围栏、终态不自动重试）。
- **Agent 接口**：本地 MCP stdio + 带鉴权的 Streamable HTTP（Bearer、限流、默认 localhost、审计日志），注册 37 个工具（研究面只读；外部提交与取消显式标注配额与成本影响）；5 个 Agent Skills（含 `multi-agent-research`）与便携插件包。
- **研究引擎生态**：在成熟开源框架之上构建统一研究层——OpenBB / Nasdaq（隔离 worker，已验证）、QuantStats 与 PyPortfolioOpt（可选适配器，案例已计算）、TradingAgents v1.0.1 CLI 适配器（已实现，WSL2 执行环境待打通）、Danelfin MCP（未配置）、QuantConnect LEAN（环境待配置）。

**关键工程决策**：概率性的 LLM 推理与确定性的量化计算必须有明确边界。模型可以总结证据、提示风险、比较情景，但金融数值必须来自来源或保持 null；缺失、冲突、过期数据显式失败关闭，不允许用模型散文填补缺口、把当前分数回填进历史或编造价格。

**工程成果**：502 个 pytest 测试通过；Ruff 与 Pyright 零错误；wheel / sdist 构建并记录 SHA-256；三个可复现研究案例（NVDA 综合研究 `PARTIAL`、SPY/QQQM/NVDA 风险研究 `COMPUTED`、约束最小波动组合 `COMPUTED`），输入保留 `REAL_RECONSTRUCTED` 标签与来源哈希。

`Python 3.12` · `Pydantic` · `MCP` · `NDJSON / SQLite` · `OpenBB / QuantStats / PyPortfolioOpt` · `多 Agent 编排`

[源码仓库](https://github.com/SiriZhao/alpha-mosaic) · [v0.3.0-rc1 Release](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.3.0-rc1) · [架构文档](https://github.com/SiriZhao/alpha-mosaic/blob/main/ARCHITECTURE.md) · [当前状态](https://github.com/SiriZhao/alpha-mosaic/blob/main/CURRENT_STATE.md) · [集成生态](https://github.com/SiriZhao/alpha-mosaic/blob/main/INTEGRATIONS.md) · [交付报告](https://github.com/SiriZhao/alpha-mosaic/blob/release/v0.3.0/reports/ALPHA_MOSAIC_V0.3.0_DELIVERY.md) · [Apache-2.0](https://github.com/SiriZhao/alpha-mosaic/blob/main/LICENSE)

### 04 / RecallForge Skill

<p align="center">
  <img src="assets/projects/recallforge-banner.svg" alt="RecallForge — 让 AI 成为你的交互式学习与复习助手" width="880">
</p>

**面向 AI 宿主的开源交互式学习 Skill，v3.0.0 已发布（2026-12-03），并已在豆包办公完成实际装载测试。** 它源于大学生日常课程学习与期末复习的真实需求：把普通 AI 聊天组织成一套具有学习状态、主动回忆、测试、反馈与复测机制的交互式工作流，而不是一组提示词。提供课程资料与目标后，它先重建知识地图，再按小模块教学、用原创题检验理解、根据真实作答安排复测。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/recallforge-loop-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/recallforge-loop-light.svg">
  <img src="assets/projects/recallforge-loop-light.svg" alt="RecallForge 学习闭环：资料、知识地图、模块教学、主动回忆、原创测验、反馈评分、变式复测、状态更新" width="1200">
</picture>

- **学习机制**：分模块教学、主动回忆、原创习题、按解题步骤给部分分、指出第一个错误、变式复测、章节掌握门槛（默认严格高于 85 分）、真题保留至明确启动的模拟考试、学习状态快照与跨会话续学。
- **Skill 工程**：`SKILL.md` + `workflows/`、`references/`、`profiles/`、`adapters/`、`agents/`、`templates/` 的目录规范；宿主按名称与描述发现技能，再按需加载评分规则、学习配置与学科指南；复杂学习过程被拆成可执行工作流，进度只根据学习者实际提交的作答更新。
- **可配置与可扩展**：Default / Sprint / Deep 学习配置、JSON 自定义（含 Schema 校验）、学科适配器与宿主能力声明；self-test 返回 `Status: READY`；Skill ZIP 与 Plugin ZIP 双发布形态。
- **跨平台宿主适配**：优先调用宿主原生交互控件回传作答；宿主不支持时降级为简短文本回复（如 `Q1 B`）。已在豆包办公实际装载并跑通学习流程；ChatGPT / Claude 提供 Skills 上传入口，Codex / Claude Code 按文件目录加载，普通聊天提示词是通用降级路径。

`Agent Skills` · `Markdown / YAML / JSON Schema` · `宿主能力声明` · `状态协议与事件回放` · `可选 Python 工具链`

[源码仓库](https://github.com/SiriZhao/recallforge-skill) · [最新 Release](https://github.com/SiriZhao/recallforge-skill/releases/latest) · [SKILL.md](https://github.com/SiriZhao/recallforge-skill/blob/main/SKILL.md) · [工程架构](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/architecture.md) · [兼容宿主](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/compatible-hosts.md) · [MIT License](https://github.com/SiriZhao/recallforge-skill/blob/main/LICENSE)

## 更多项目与学习实践

**[RecallForge AI](https://github.com/SiriZhao/recallforge-ai)** — 独立的全栈 AI 学习与复习工作台（v0.6.0）。React 19 + Vite 前端、FastAPI 后端；多格式资料解析与 OCR、来源证据与知识重建、LLM 驱动的学习包生成、主动回忆与模拟考试、Markdown / DOCX / PDF / Anki 导出、异步任务与 Windows 安装包。与 RecallForge Skill 的区别：前者是独立应用，后者是面向 AI 宿主的 Skill 工作流。[v0.6.0 Release](https://github.com/SiriZhao/recallforge-ai/releases/tag/v0.6.0)

**[Meridian Alpha](https://github.com/SiriZhao/meridian-alpha)** — 证据驱动的组合决策支持基础设施。状态化工作流、确定性风险控制、SQLite 模拟账本（仅模拟成交）、结构化 AI 研究、CLI / PowerShell / Skill / MCP 共享同一应用服务、可审计决策记录。当前边界为 `PAPER_ONLY`：无券商登录、无订单提交。与 Alpha Mosaic 的区别：Meridian 面向"人工授权决策的控制面"，Alpha Mosaic 面向"Agent 原生研究枢纽"，两者运行时与账本语义独立。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/meridian-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/meridian-light.svg">
  <img src="assets/projects/meridian-light.svg" alt="Meridian Alpha 决策阶段：数据、研究、决策、风险门控后进入模拟账本；券商执行禁用" width="720">
</picture>

[源码](https://github.com/SiriZhao/meridian-alpha) · [系统边界 ADR-001](https://github.com/SiriZhao/meridian-alpha/blob/main/docs/adr/ADR-001-system-boundaries.md)

**[C·Path](https://github.com/SiriZhao/c-path)** — 浏览器端 C 语言学习平台，零安装在线运行。48 道原创练习与 240 个本地测试；Sandrun/xcc 在 iframe + Worker 沙箱中执行 C，提供 stdin/stdout/stderr、编译诊断、退出码与超时限制；浏览器本地学习状态（草稿、进度、导出导入）；React 19 + TypeScript 严格模式 + Vite，Vitest 与 Playwright 自动化，GitHub Pages 静态部署。[在线体验](https://sirizhao.github.io/c-path/)

## 工程方法

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/ai-engineering-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile/ai-engineering-light.svg">
  <img src="assets/profile/ai-engineering-light.svg" alt="工程流程：问题、规格、架构、AI 辅助实现、验证、发布、迭代，含人工决策与人工审查门" width="1200">
</picture>

我把 AI 编程 Agent 当作工程协作者，用规格驱动的方式组织整个开发过程。一个典型任务的完整路径：

1. **问题定义**：从真实学习、科研或使用场景出发，写清要解决什么、不解决什么。
2. **技术规格**：理解现有系统，写出模块边界、数据契约与验收标准。
3. **架构决策**：技术选型与边界划分由我负责；概率性组件与确定性组件明确分离。
4. **AI 辅助实现**：Codex、Claude Code、DeepSeek 等工具参与代码理解、实现与调试；复杂任务按工作区与模块边界拆分给多个 Agent 并行推进。
5. **人工审查与验证**：我审查生成代码、解释测试结果；单元 / 集成 / 回归测试、覆盖率门槛与跨平台构建缺一不可。
6. **发布与维护**：CI/CD、版本管理、Release 资产与校验和、changelog、文档与实验记录保持系统可维护。

需求、架构、实现指导、验证、调试、研究判断与维护是我的实际职责；AI 工具放大执行效率，工程判断与验收标准始终由人掌握。每个项目都把测试记录、验证证据与版本边界写进文档，让成果可以被检查、被复现、被继续扩展。

## 研究方向

**计算机科学与人工智能**：Software Engineering · Applied AI · Agentic AI · Multi-Agent Systems · Algorithm Engineering · Computer Vision

**机器人与软硬件系统**：Robotics · Edge AI · Embedded Systems · Motion Estimation & Prediction · Intelligent Systems · Hardware–Software Integration · Mechatronics

**交叉学科应用**：Intelligent Agriculture · Precision Agriculture · Industrial Automation · Intelligent Manufacturing

农学与计算机的交叉是我的优势来源：作物与害虫场景为视觉感知、运动估计和机器人系统提供了真实问题来源，智能农业是这条交叉路径的自然延伸。我对以下机会保持开放：科研合作、开源协作、软件工程实习、AI 与算法方向实习、智能机器人与嵌入式方向实践，以及未来的跨学科研究机会。

## 开源与协作

- **持续维护的公开项目**：CleanText Studio（12 语言 README 与界面、Release 与 changelog、安全策略、第三方许可清单）、Alpha Mosaic、RecallForge Skill / AI、Meridian Alpha、C·Path 均配有贡献指南、测试与 CI。
- **归属与许可**：自有项目采用 MIT / Apache-2.0；集成的第三方框架（OpenBB、TradingAgents、QuantStats、PyPortfolioOpt、Sandrun/xcc 等）保留上游归属与许可，并在文档中说明集成方式。
- **欢迎参与**：试用、可复现的问题报告、文档与翻译改进、宿主验收记录都是有价值的贡献。

## GitHub 活动

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/generated/snake-light.svg">
  <img src="assets/generated/snake-light.svg" alt="Siri Zhao 公开 GitHub 贡献轨迹" width="880">
</picture>

[活动工作流](https://github.com/SiriZhao/SiriZhao/actions/workflows/activity.yml)每周一、周四基于公开数据自动重绘贡献轨迹，仅提交有变化的文件。

## 联系与链接

- [GitHub 主页](https://github.com/SiriZhao) · [公开仓库](https://github.com/SiriZhao?tab=repositories)
- [CleanText Studio](https://github.com/SiriZhao/CleanText-Studio) · [Alpha Mosaic](https://github.com/SiriZhao/alpha-mosaic) · [RecallForge Skill](https://github.com/SiriZhao/recallforge-skill) · [C·Path](https://github.com/SiriZhao/c-path)

欢迎通过 GitHub Issue 或仓库讨论交流应用 AI、研究工程、软件系统与实习机会。GitHub 是目前维护的公开联系渠道。