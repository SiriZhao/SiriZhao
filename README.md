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

我的学习路径从交叉学科的真实问题出发：课程与科研中的文档处理、期末复习、农业机器人感知、量化研究流程，先后变成了可以运行、可以验证、可以持续维护的开源软件。我习惯把一个想法从需求说明推进到架构设计、模块实现、测试、打包与发布，并把验证记录和边界写进文档，让他人能够检查与扩展。

四个代表项目串成一条主线：**CleanText Studio** 体现完整软件产品与工程系统的构建；**PestMotion** 体现算法研究、计算机视觉与软硬件协同；**Alpha Mosaic** 体现 Agent 原生架构与多 Agent 研究工作流；**RecallForge Skill** 体现对 Agent Skill、人机交互与真实学习需求的理解。它们共享同一种方法：先做出可用原型，记录真正完成的验证，让不确定性保持可见。

## 技术栈

按技术领域汇总，覆盖代表项目与其他公开项目中实际使用的技术。未标注者表示已在公开项目中应用；**开发中**指尚未发布的候选分支；**研究中 / 计划**指学习、验证或规划阶段，不代表已部署能力。

| 技术领域 | 技术、框架与方法 | 主要应用方向 |
| --- | --- | --- |
| 编程语言 | Python（主力）· C · JavaScript / TypeScript · SQL · Shell / PowerShell · HTML / CSS | 软件工程、算法、题库与自动化 |
| Web 前端 | React 19 · Vite · TypeScript · Web Workers · LocalStorage · Radix UI / CodeMirror 6（开发中） | C·Path、RecallForge AI、CleanText Web |
| 桌面应用 | PySide6 / Qt · Tauri 2（开发中）· Rust 壳层（实验性）· PyInstaller · Inno Setup | CleanText 桌面端、RecallForge AI Windows 包 |
| 后端与服务 | FastAPI · REST API · 异步任务 · 进程间通信（sidecar 协议）· 子进程管理与隔离 | RecallForge AI、CleanText v3 引擎、Alpha Mosaic worker |
| 数据存储与处理 | SQLite · Pydantic 数据契约 · JSON / JSONL / NDJSON · NumPy · Pandas | 模拟账本、任务存储、因子与数据处理 |
| 文档处理 | Markdown AST · DOCX / OOXML · OMML 公式 · LaTeX 解析 · mammoth / turndown / docx · OCR（RapidOCR / Tesseract） | CleanText 转换引擎、RecallForge 资料解析 |
| 人工智能 | LLM API 集成（BYOK）· llama.cpp 本地推理（开发中）· Qwen3.5 GGUF 量化模型（开发中）· 结构化输出 · 提示工程 · 敏感信息扫描 | CleanText AI 写作、RecallForge 内容生成 |
| Agent 系统 | MCP（stdio / Streamable HTTP）· Agent Skills · 工具调用 · 多 Agent 编排 · 外部 Agent 适配器 · 证据溯源与评估 | Alpha Mosaic、RecallForge Skill、Meridian Alpha |
| 计算机视觉 | OpenCV · YOLO 检测接入 · 多目标跟踪 · 全局数据关联与身份管理 | PestMotion（私有科研） |
| 数学与算法 | Kalman 滤波（Joseph 形式）· Mahalanobis 门限 · CV / CA / CTRV-lite · IMM · 自适应模型选择 · 影子评估 | 运动状态估计与短时预测研究 |
| 嵌入式与边缘计算 | Kendryte K230 / CanMV · Jetson Orin NX · ARM64 / Ubuntu · UART / USB / TCP / RTSP · CUDA / TensorRT（部署环境） | 端侧视觉接入；实机验收待完成 |
| 机器人与自动化 | 坐标转换与空间映射（研究中）· 观察式规划建议 · RoboMaster C 板集成（团队）· ROS 2 / 导航（计划） | 农业机器人系统集成研究 |
| 量化与数据研究 | OpenBB · QuantStats · PyPortfolioOpt · TradingAgents 适配 · Danelfin / LEAN（未配置 / 受阻）· 因子研究 · 回测诊断 | Alpha Mosaic、Meridian Alpha |
| 测试与质量保障 | pytest · Vitest · Playwright · ruff · mypy / Pyright · 回归与覆盖率门槛 · pip-audit · SBOM | 全部公开项目 CI |
| DevOps 与部署 | Git / GitHub Actions · Docker · WSL2 · Linux · GitHub Pages · 跨平台打包 · Release 工程 | 自动化发布与静态部署 |
| 产品与交互设计 | UI/UX 迭代 · 12 语言国际化（含 RTL）· 深浅主题 · 宿主原生交互与降级设计 | CleanText、RecallForge Skill |

## 代表项目

| # | 项目 | 一句话定位 | 状态 |
| --- | --- | --- | --- |
| 01 | [CleanText Studio](#01--cleantext-studio) | 本地优先的智能文本与文档工作台 | 公开 · v2.5.5-r1 已发布 · v3.0.0 开发中 |
| 02 | [PestMotion](#02--pestmotion--农业机器人科研系统) | 农业机器人运动智能科研系统 | 本科科研 · 源码暂不公开 |
| 03 | [Alpha Mosaic](#03--alpha-mosaic) | Agent 原生量化研究枢纽 | 公开 · v0.3.0-rc1 预发布 |
| 04 | [RecallForge Skill](#04--recallforge-skill) | 面向 AI 宿主的交互式学习 Skill | 公开 · v3.0.0 已发布 |

### 01 / CleanText Studio

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/cleantext-light.png">
  <img src="assets/projects/cleantext-light.png" alt="CleanText Studio v2.5.5 桌面工作台：源文档、结构化预览与清理规则" width="880">
</picture>

**本地优先的智能文本与文档工作台，覆盖 Windows、macOS、Linux 与 Web。** 它已经从"清除 Markdown 符号的小工具"发展为完整的文档工程产品：智能清理、Markdown / TXT / DOCX 结构化转换、表格与公式处理、预览诊断、可选 AI 写作与 Prompt Studio（v3 开发中）。当前正式发布为 **v2.5.5-r1**；下一代 **v3.0.0** 正在本地开发，尚未发布。

- **结构感知转换**：解析 Markdown / HTML / DOCX 为统一文档树，保留标题、列表、链接、代码、表格与受支持公式；桌面端可将识别出的 LaTeX / OMML 公式导出为可编辑 Word 公式。
- **确定性 Agent-ready Markdown**：识别编号步骤、保留代码块与路径，不调用任何模型，输出可复现。
- **桌面与 Web 双客户端**：桌面端提供文件队列、完整 Word 处理与可选 AI 精修；Web 端在浏览器 Worker 内本地处理单文件（≤20 MiB），清理与转换流程不上传文件内容。
- **可选 AI 精修（BYOK）**：桌面端配置自己的提供商与密钥，选中文本、检查请求、确认后才发送；密钥存入系统凭据库。
- **产品工程**：12 种界面语言（含 RTL 阿拉伯语）、浅 / 深 / 跟随系统主题、诊断与导出审查流程。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/cleantext-architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/cleantext-architecture-light.svg">
  <img src="assets/projects/cleantext-architecture-light.svg" alt="CleanText Studio 架构：确定性文档引擎与可选 AI 层互补，桌面与 Web 双客户端" width="1200">
</picture>

**为什么传统算法与大模型同时存在**：确定性引擎负责结构解析、精确转换与可复现输出——这些任务要求每个符号都可解释、可回归测试；LLM 负责语义理解、写作、改写与指令生成——这些任务没有唯一正确答案。两者在架构上互补：AI 建议必须经过用户审查才能进入文档树，而不是替代结构引擎。

**我的贡献**：个人项目。负责产品定义、架构设计、实现指导、测试与发布维护；AI 编程 Agent 参与实现，需求、架构决策、代码审查与验收由我完成（见[工程方法](#工程方法)）。

`Python 3.12` · `PySide6 / Qt` · `TypeScript / Vite / Web Workers` · `Markdown AST / OOXML / OMML` · `pytest / Vitest / Playwright`

[源码仓库](https://github.com/SiriZhao/CleanText-Studio) · [在线 Web 工作台](https://sirizhao.github.io/CleanText-Studio/) · [最新 Release](https://github.com/SiriZhao/CleanText-Studio/releases/latest) · [用户指南](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/USER_GUIDE.md) · [架构文档](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/ARCHITECTURE.md) · [MIT License](https://github.com/SiriZhao/CleanText-Studio/blob/main/LICENSE)

<details>
<summary><strong>v3.0.0 开发候选（未发布）</strong>：新一代前端、本地模型与真实候选截图</summary>

v3.0.0 正在本地开发分支推进，**尚未发布、尚未推送公开仓库**。已完成的候选工作包括：

- **新前端与桌面壳**：React 19 + Radix UI + CodeMirror 6 + KaTeX，Tauri 2（Rust）桌面壳；Python 引擎以 sidecar 进程通过协议 v1 提供健康检查、清理与转换服务。
- **本地模型推理**：集成固定版本的 llama.cpp 运行时，模型目录提供 Qwen3.5-2B / 4B 的 Q4_K_M GGUF 量化模型，按硬件检测推荐 Lite / Standard 档位；云端 BYOK 提供商保留。
- **AI 写作与 Prompt Studio**：写作任务控制、指令资产库、场景模板与工作流视图；12 个语言目录完成交互键审计。
- **候选验证记录**：Web 生产构建通过；50 个 Vitest 测试、15 个 Chromium E2E 用例通过；Python 回归覆盖率 91.47%；便携 Windows 候选包（应用 + 引擎 + 运行时）直接运行验证通过。**MSI / NSIS 安装包与原生 Tauri 窗口检查尚未完成**，本地模型推理未在浏览器构建中实测。

以下截图来自运行中的 v3 候选 Web 工作台（Chromium 真实采集，非原生窗口）：

<img src="assets/projects/cleantext-v3-prompt-studio.png" alt="CleanText Studio v3.0.0 开发候选：Prompt Studio 指令资产库与场景模板（英文浅色界面）" width="880">

<img src="assets/projects/cleantext-v3-ai-writing.png" alt="CleanText Studio v3.0.0 开发候选：AI 写作工作台任务控制与源 / 结果双栏（德文深色界面）" width="880">

</details>

<details>
<summary>扩展实践：Anna-compatible Edition（未发布草稿）</summary>

基于同一 CleanText 核心曾开发一个宿主兼容适配版，加入采样、APS Files DOCX 导入导出（哈希校验）、Schema 4 SPA 接线与 Executa JSON-RPC 集成，并围绕宿主契约做更严格校验。它是冻结在 `1.0.0` 的**未发布草稿**，没有公开仓库或 Release，仅作为 CleanText 核心的工程扩展实践记录，不是第二个公开产品。

</details>

### 02 / PestMotion — 农业机器人科研系统

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/pestmotion-architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile/pestmotion-architecture-light.svg">
  <img src="assets/profile/pestmotion-architecture-light.svg" alt="PestMotion 科研系统概览：视觉与边缘感知、运动智能、机器人集成三层；实线为已验证，虚线为研究中或团队边界" width="1200">
</picture>

**本科科研项目 · 源码暂不公开。** PestMotion 是面向智慧农业机器人（SRT）场景的运动智能研究系统，把外部检测流与 K230 UART v1.1 报告转换为带溯源的类型化 `DetectionFrame`，再串联多目标跟踪、图像坐标运动状态估计、短时运动预测、回放诊断与观察式规划建议。它不是普通目标跟踪软件，而是覆盖"感知 → 估计 → 预测 → 规划接口 → 机器人协同"的科研工程档案。

**我的职责边界**：机器视觉数据接入与契约、检测标准化、跟踪与预测算法、可视化与实验系统、观察式规划路径。YOLO 模型训练与数据集、机械结构、硬件电路与底盘控制属于团队工作，不作为我的个人成果展示。

**Motion Intelligence — 算法工程**

- 多目标身份管理：Kalman 滤波（Joseph 形式协方差更新）、Mahalanobis 距离门限、全局数据关联。
- 多模型运动预测：CV / CA / 加速度补偿 / CTRV-lite / IMM；自适应与场地自适应模型选择、影子评估与基线比较。
- 为什么需要状态估计：检测框逐帧抖动且可能丢失，直接差分得到的"速度"不可用；滤波估计在观测噪声与缺帧下维持一致的运动状态。为什么需要多模型：害虫爬行、停驻、转向对应不同运动模式，单一模型会在模式切换处系统性偏差，因此用模型选择与影子评估让复杂候选在不成熟时保持旁路。
- 算法输出转化为结构化数据（轨迹、诊断、规划建议），供其他系统消费；通过版本化 JSONL 回放、故障注入与三轨分离基准（解码器 / 全管线 / 回放 I/O）定位问题。

**Vision — 计算机视觉与边缘感知**

YOLO 检测接入与标准化、OpenCV 图像处理、K230 / CanMV 视觉端 UART v1.1 数据接入、USB 与 LAN/RTSP/TCP 工作流。目标平台为 NVIDIA Jetson Orin NX 16GB 与 Kendryte K230（ARM64 / Ubuntu）；CUDA 与 TensorRT 属于部署环境与推理运行时，**不构成 GPU 底层编程能力声明**。

**Robotics — 系统集成研究（研究中 / 计划）**

图像坐标到机器人空间的映射、ROS 2 数据接口、RoboMaster C 板相关集成、底盘与自主巡检、未来空间感知与导航，均处于研究或规划阶段，图中以虚线表示；机械与电子部分为团队职责。

<img src="assets/profile/pestmotion-studio-live.jpg" alt="PestMotion Studio 真实 Windows USB/CanMV 预览采集：相机画面与运行时诊断" width="880">

<sub>真实 Windows Studio USB/CanMV 验证记录采集；展示工作台界面证据，不代表 Jetson / K230 实机验收完成。</sub>

**证据边界**：`STABLE_CV`（传统跟踪器 + CV 预测）为安全默认；Robust / IMM / Adaptive 等高级配置保持显式研究或影子选择。主机端 Windows 软件已验证；**真实串口硬件、Jetson / K230 端侧与 ARM64 运行时验收、长时间场地质量仍待完成**。系统不含电机、激光、PWM、CAN 或任何执行器控制回路。涉及潜在知识产权，公开内容以已授权部分为限，不公开私有源码、内部参数与实验数据。

`Python` · `OpenCV` · `Kalman / IMM` · `UART / USB / TCP / RTSP` · `K230 / Jetson Orin NX` · `回放与实验评估`

`本科科研项目` · `源码暂不公开` · `实机验收待完成`

### 03 / Alpha Mosaic

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/alpha-architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/alpha-architecture-light.svg">
  <img src="assets/projects/alpha-architecture-light.svg" alt="Alpha Mosaic Agent 原生架构：宿主与 Skills 经 MCP 进入单一 ApplicationService，外部 Agent 基础层监督适配器、NDJSON 事件与任务存储，研究引擎产出证据报告" width="1200">
</picture>

**Agent 原生量化研究枢纽（Agent-native Quantitative Research Hub）。** 它把优秀的开源数据与量化研究框架组织进统一的研究架构：证据采集与溯源、确定性因子、多 Agent 协作、外部 Agent 集成、可复现研究流程与可审计报告。当前为 **v0.3.0-rc1 预发布**（2026-12-03）。它是研究基础设施，**没有券商接口、没有订单路径、不宣称已验证的超额收益**。

- **单一编排边界**：`ApplicationService` 是唯一编排权威；域契约不导入 CLI / MCP / 提供商内部；Pydantic 契约携带来源、时间戳、货币、数据质量与 PIT 守卫。
- **External Agent Foundation**：适配器契约与注册表（版本绑定发现）、Worker 监督器（固定命令、`shell=False`、发行版白名单、输出与时限、脱敏、进程组终止）、NDJSON v1 事件解析（序列、工具证据、来源、缺失引用）、SQLite 任务存储（幂等键、重启 `INTERRUPTED` 围栏、终态不自动重试）。
- **Agent 接口**：本地 MCP stdio + 带鉴权的 Streamable HTTP（Bearer、限流、默认 localhost、审计日志），注册 37 个工具（研究面只读；外部提交与取消显式标注配额与成本影响）；5 个 Agent Skills（含 `multi-agent-research`）与便携插件包。
- **研究引擎生态**：OpenBB / Nasdaq（隔离 worker，已验证）、QuantStats 与 PyPortfolioOpt（可选适配器，案例已计算）、TradingAgents v1.0.1 CLI 适配器（**已实现但 WSL2 执行受阻，报告 `ADAPTER_PRESENT / UNAVAILABLE`，未发生真实模型调用**）、Danelfin MCP（未配置）、QuantConnect LEAN（环境受阻）。第三方框架的能力不等于个人原创成果。

**关键工程决策**：概率性的 LLM 推理与确定性的量化计算必须有明确边界。模型可以总结证据、提示风险、比较情景，但金融数值必须来自来源或保持 null；缺失、冲突、过期数据显式失败关闭，不允许用模型散文填补缺口、把当前分数回填进历史或编造价格。

**可核验记录**：502 个 pytest 测试通过；Ruff 与 Pyright 零错误；wheel / sdist 构建并记录 SHA-256；三个可复现研究案例（NVDA 综合研究 `PARTIAL`、SPY/QQQM/NVDA 风险研究 `COMPUTED`、约束最小波动组合 `COMPUTED`），输入保留 `REAL_RECONSTRUCTED` 标签与来源哈希。远程 ChatGPT 工具调用仍为 `NOT_VERIFIED`。

`Python 3.12` · `Pydantic` · `MCP` · `NDJSON / SQLite` · `OpenBB / QuantStats / PyPortfolioOpt` · `多 Agent 编排`

[源码仓库](https://github.com/SiriZhao/alpha-mosaic) · [v0.3.0-rc1 Release](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.3.0-rc1) · [架构文档](https://github.com/SiriZhao/alpha-mosaic/blob/main/ARCHITECTURE.md) · [当前状态](https://github.com/SiriZhao/alpha-mosaic/blob/main/CURRENT_STATE.md) · [集成生态](https://github.com/SiriZhao/alpha-mosaic/blob/main/INTEGRATIONS.md) · [交付报告](https://github.com/SiriZhao/alpha-mosaic/blob/release/v0.3.0/reports/ALPHA_MOSAIC_V0.3.0_DELIVERY.md) · [Apache-2.0](https://github.com/SiriZhao/alpha-mosaic/blob/main/LICENSE)

### 04 / RecallForge Skill

<p align="center">
  <img src="assets/projects/recallforge-banner.svg" alt="RecallForge — 让 AI 成为你的交互式学习与复习助手" width="880">
</p>

**面向 AI 宿主的开源交互式学习 Skill，v3.0.0 已发布（2026-12-03）。** 它源于大学生日常课程学习与期末复习的真实需求：把普通 AI 聊天组织成一套具有学习状态、主动回忆、测试、反馈与复测机制的交互式工作流，而不是一组提示词。提供课程资料与目标后，它先重建知识地图，再按小模块教学、用原创题检验理解、根据真实作答安排复测。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/recallforge-loop-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/recallforge-loop-light.svg">
  <img src="assets/projects/recallforge-loop-light.svg" alt="RecallForge 学习闭环：资料、知识地图、模块教学、主动回忆、原创测验、反馈评分、变式复测、状态更新" width="1200">
</picture>

- **学习机制**：分模块教学、主动回忆、原创习题、按解题步骤给部分分、指出第一个错误、变式复测、章节掌握门槛（默认严格高于 85 分）、真题保留至明确启动的模拟考试、学习状态快照与跨会话续学。
- **Skill 工程**：`SKILL.md` + `workflows/`、`references/`、`profiles/`、`adapters/`、`agents/`、`templates/` 的目录规范；宿主按名称与描述发现技能，再按需加载评分规则、学习配置与学科指南；复杂学习过程被拆成可执行工作流，进度只根据学习者实际提交的作答更新。
- **可配置与可扩展**：Default / Sprint / Deep 学习配置、JSON 自定义（含 Schema 校验）、学科适配器与宿主能力声明；self-test 返回 `Status: READY`；Skill ZIP 与 Plugin ZIP 双发布形态。
- **宿主适配与降级**：优先调用宿主原生交互控件回传作答；宿主不支持时降级为简短文本回复（如 `Q1 B`）。ChatGPT / Claude 的 Skills 上传入口可用，但**原生控件与答案回传仍待真实宿主验收**；Codex / Claude Code 按文件目录加载；普通聊天提示词是通用降级路径。不声称所有平台都支持完整 Skill 安装。

`Agent Skills` · `Markdown / YAML / JSON Schema` · `宿主能力声明` · `状态协议与事件回放` · `可选 Python 工具链`

[源码仓库](https://github.com/SiriZhao/recallforge-skill) · [最新 Release](https://github.com/SiriZhao/recallforge-skill/releases/latest) · [SKILL.md](https://github.com/SiriZhao/recallforge-skill/blob/main/SKILL.md) · [工程架构](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/architecture.md) · [兼容宿主](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/compatible-hosts.md) · [MIT License](https://github.com/SiriZhao/recallforge-skill/blob/main/LICENSE)

## 更多项目与学习实践

**[RecallForge AI](https://github.com/SiriZhao/recallforge-ai)** — 独立的全栈 AI 学习与复习工作台（v0.6.0）。React 19 + Vite 前端、FastAPI 后端；多格式资料解析与 OCR、来源证据与知识重建、LLM 驱动的学习包生成、主动回忆与模拟考试、Markdown / DOCX / PDF / Anki 导出、异步任务与 Windows 安装包。与 RecallForge Skill 的区别：前者是独立应用，后者是面向 AI 宿主的 Skill 工作流。[v0.6.0 Release](https://github.com/SiriZhao/recallforge-ai/releases/tag/v0.6.0)

**[Meridian Alpha](https://github.com/SiriZhao/meridian-alpha)** — 证据驱动的组合决策支持基础设施。状态化工作流、确定性风险控制、SQLite 模拟账本（仅模拟成交）、结构化 AI 研究、CLI / PowerShell / Skill / MCP 共享同一应用服务、可审计决策记录。当前边界为 `PAPER_ONLY`：无券商登录、无订单提交、无实盘收益声明。与 Alpha Mosaic 的区别：Meridian 面向"人工授权决策的控制面"，Alpha Mosaic 面向"Agent 原生研究枢纽"，两者运行时与账本语义独立。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/projects/meridian-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/projects/meridian-light.svg">
  <img src="assets/projects/meridian-light.svg" alt="Meridian Alpha 决策阶段：数据、研究、决策、风险门控后进入模拟账本；券商执行禁用" width="720">
</picture>

[源码](https://github.com/SiriZhao/meridian-alpha) · [系统边界 ADR-001](https://github.com/SiriZhao/meridian-alpha/blob/main/docs/adr/ADR-001-system-boundaries.md)

**[C·Path](https://github.com/SiriZhao/c-path)** — 浏览器端 C 语言学习平台，零安装在线运行。48 道原创练习与 240 个本地测试；Sandrun/xcc 在 iframe + Worker 沙箱中执行 C，提供 stdin/stdout/stderr、编译诊断、退出码与超时限制；浏览器本地学习状态（草稿、进度、导出导入）；React 19 + TypeScript 严格模式 + Vite，Vitest 与 Playwright 自动化，GitHub Pages 静态部署。[在线体验](https://sirizhao.github.io/c-path/)

**[CS61A-Assignments](https://github.com/SiriZhao/CS61A-Assignments)** — 计算机科学基础学习记录。Fork 自 [InsideEmpire/CS61A-Assignments](https://github.com/InsideEmpire/CS61A-Assignments)（UC Berkeley CS61A 2024 Fall 课程材料），用于个人练习与基础巩固。课程材料版权归上游与 UC Berkeley 所有；这不是我的原创项目，也不代表我就读于 UC Berkeley 或获得该校课程认证。

## 工程方法

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/ai-engineering-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile/ai-engineering-light.svg">
  <img src="assets/profile/ai-engineering-light.svg" alt="工程流程：问题、规格、架构、AI 辅助实现、验证、发布、迭代，含人工决策与人工审查门" width="1200">
</picture>

我把 AI 编程 Agent 当作工程协作者，而不是代码自动贩卖机。一个典型任务的完整路径：

1. **问题定义**：从真实学习、科研或使用场景出发，写清要解决什么、不解决什么。
2. **技术规格**：理解现有系统，写出模块边界、数据契约与验收标准。
3. **架构决策**：技术选型与边界划分由我负责；概率性组件与确定性组件明确分离。
4. **AI 辅助实现**：Codex、Claude Code、DeepSeek 等工具参与代码理解、实现与调试；复杂任务按工作区与模块边界拆分给多个 Agent 并行推进。
5. **人工审查与验证**：我审查生成代码、解释测试结果；单元 / 集成 / 回归测试、覆盖率门槛与跨平台构建缺一不可。
6. **发布与维护**：CI/CD、版本管理、Release 资产与校验和、changelog、文档与实验记录保持系统可维护。

AI 生成的代码不被描述为纯手写，项目贡献也不被归结为 AI 自动生成：需求、架构、实现指导、验证、调试、研究判断与维护是我的实际职责。通过的测试只证明它覆盖的行为，不证明生产环境完全可靠——这条边界写进每个项目的文档。

## 研究方向

这些是我的研究兴趣与希望深入的学习方向，不代表已全部达到专业研究水平。

**计算机科学与人工智能**：Software Engineering · Applied AI · Agentic AI · Multi-Agent Systems · Algorithm Engineering · Computer Vision

**机器人与软硬件系统**：Robotics · Edge AI · Embedded Systems · Motion Estimation & Prediction · Intelligent Systems · Hardware–Software Integration · Mechatronics

**交叉学科应用**：Intelligent Agriculture · Precision Agriculture · Industrial Automation · Intelligent Manufacturing

农学背景不是需要摆脱的标签：作物与害虫场景为视觉感知、运动估计和机器人系统提供了真实问题来源，智能农业是这条交叉路径的自然延伸。我对以下机会保持开放：科研合作、开源协作、软件工程实习、AI 与算法方向实习、智能机器人与嵌入式方向实践，以及未来的跨学科研究机会。

## 开源与协作

- **持续维护的公开项目**：CleanText Studio（12 语言 README 与界面、Release 与 changelog、安全策略、第三方许可清单）、Alpha Mosaic、RecallForge Skill / AI、Meridian Alpha、C·Path 均配有贡献指南、测试与 CI。
- **归属与许可**：自有项目采用 MIT / Apache-2.0；第三方框架（OpenBB、TradingAgents、QuantStats、PyPortfolioOpt、Sandrun/xcc 等）与课程材料（CS61A）保留上游归属与许可边界，集成不等于原创，也不授予数据再分发权利。
- **欢迎参与**：试用、可复现的问题报告、文档与翻译改进、宿主验收记录都是有价值的贡献。目前没有向第三方上游提交代码的贡献记录，本页不做此类声明。

## GitHub 活动

项目说明本身比贡献计数更有信息量。以下静态资产由仓库内工作流基于公开数据生成，作为公开仓库活动的安静记录。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/generated/activity-light.svg">
  <img src="assets/generated/activity-light.svg" alt="Siri Zhao 公开 GitHub 仓库活动静态快照" width="880">
</picture>

<details>
<summary>贡献轨迹（装饰性）</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/generated/snake-light.svg">
  <img src="assets/generated/snake-light.svg" alt="Siri Zhao 公开 GitHub 贡献轨迹" width="880">
</picture>

</details>

[活动工作流](https://github.com/SiriZhao/SiriZhao/actions/workflows/activity.yml)每周一、周四自动重绘这些资产，仅提交有变化的文件；不伪造贡献、Star、语言或时间统计，也不为显示活跃而制造无意义提交。

## 联系与链接

- [GitHub 主页](https://github.com/SiriZhao) · [公开仓库](https://github.com/SiriZhao?tab=repositories)
- [CleanText Studio](https://github.com/SiriZhao/CleanText-Studio) · [Alpha Mosaic](https://github.com/SiriZhao/alpha-mosaic) · [RecallForge Skill](https://github.com/SiriZhao/recallforge-skill) · [C·Path](https://github.com/SiriZhao/c-path)

欢迎通过 GitHub Issue 或仓库讨论交流应用 AI、研究工程、软件系统与实习机会。GitHub 是目前维护的公开联系渠道。