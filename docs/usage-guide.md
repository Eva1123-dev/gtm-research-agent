# gtm-research-agent 使用与演示指南

`gtm-research-agent` 是一个基于多 Agent 编排的海外产品 GTM（Go-To-Market）调研工具：输入一个产品名或关键词，自动产出竞品分析、GTM 策略、落地页文案初稿与 SEO 选题四部分内容，并通过联网搜索保证信息可溯源、通过内容质检减少夸大与错误。

本文档面向第一次接触本项目的读者，介绍项目功能、架构、技术栈、本地搭建与运行方式，并给出一次完整运行的演示流程。

---

## 一、核心功能

输入：一个海外产品或关键词（可选：目标市场、产品简介）。

输出一份 Markdown 报告，包含四个板块：

1. **竞品对比表**：3 个直接竞品 × 定位 / 核心卖点 / 定价 / 目标用户 / 来源 URL
2. **GTM 策略建议**：定位建议、定价策略、3 个最值得投入的获客渠道
3. **落地页文案初稿**：H1、H2、3 个卖点、CTA（面向海外市场默认全英文）
4. **SEO 选题**：10 个目标用户真实会搜的英文 query，每条附用户意图说明

项目特点：

- **多 Agent 协作**：Supervisor 主 Agent 负责规划与整合；同步子 Agent `market-researcher` 负责联网竞品调研；异步子 Agent `content-writer` 在后台生成落地页文案
- **来源可追溯**：调研子 Agent 通过 Tavily 搜索真实网页，表格保留来源 URL；查不到的信息明确标 `[需核实]`，不编造数字
- **输出前自检**：主 Agent 读取 `skills/content-review/SKILL.md`，对语言、格式、来源、一致性、产出数量做质检并直接修正
- **验收闭环**：`evals/` 提供 5 个固定测试用例、7 项检查清单、错误归因与改进记录
- **可观测**：接入 LangSmith Tracing，可查看每次运行的调用轨迹、耗时与 Token 用量

---

## 二、架构说明

### 2.1 架构图

```mermaid
flowchart TB
    U["用户输入<br/>产品名 / 关键词（如 Notion）"] --> CLI["main.py<br/>LangGraph SDK 客户端"]

    CLI -->|"runs.wait('supervisor')"| S

    subgraph SRV["本地 langgraph dev 服务（127.0.0.1:2024，--n-jobs-per-worker 4）"]
        direction TB
        S["Supervisor 主 Agent<br/>create_deep_agent + AGENTS.md"]

        S -->|"① task 同步委派"| MR["market-researcher 子 Agent<br/>独立上下文 + analyze-market skill"]
        MR -->|"tavily_search（≤8 次）"| T["Tavily 网页搜索"]
        T --> MR
        MR -->|"竞品表 + 来源 URL + 置信度标注"| S

        S -->|"② start_async_task 启动，不等待"| CW["content-writer 异步子 Agent<br/>独立图 content_writer"]
        CW -->|"英文落地页文案成稿"| S

        S -->|"③ 输出前读取 skill"| CR["skills/content-review<br/>质检清单（语言/格式/来源/一致性/数量）"]
    end

    S -->|"④ GTM 策略 + SEO 选题"| R["完整 Markdown 报告<br/>（四板块）"]
    R --> OUT["outputs/<br/>自动避让重名：-v2 / -v3 / ..."]
    S -.->|"LangSmith Tracing"| LS["LangSmith<br/>Trace 树 / 耗时 / Token / 成本"]
    MR -.-> LS
    CW -.-> LS
```

Mermaid 不渲染时的纯文本版：

```
用户输入 ──▶ main.py（LangGraph SDK 客户端）
                 │ runs.wait("supervisor")
                 ▼
        ┌─ 本地 langgraph dev 服务 ─────────────────────────────┐
        │  Supervisor（create_deep_agent + 根 AGENTS.md）        │
        │   ├─ ① task 同步委派 ─▶ market-researcher             │
        │   │                      └─ tavily_search（真实网页） │
        │   │                        返回竞品表 + 来源 URL       │
        │   ├─ ② start_async_task ─▶ content-writer（独立图）   │
        │   │                        后台生成英文落地页文案      │
        │   ├─ ③ 读 skills/content-review 自检并修正            │
        │   └─ ④ 写 GTM 策略 + SEO ─▶ 完整四板块报告            │
        └───────────────────────────────────────────────────────┘
                 │
                 ├─▶ outputs/<产品>-gtm-report.md（自动避让重名）
                 └─▶ LangSmith Trace（Supervisor / 子 Agent / 异步任务 / 耗时 / Token）
```

### 2.2 关键设计取舍

- 搜索工具只挂在 `market-researcher` 上，主 Agent 不直接联网：调研与策略分离，主上下文只接收结论，不被搜索结果占满
- `content-writer` 是真正的异步子 Agent（独立图 + 独立 thread）：主 Agent 启动后继续写 GTM 策略与 SEO，最后用 `check_async_task` 取回成稿整合
- 输出前使用 `content-review` skill 自检，发现问题直接修正后再输出

---

## 三、技术栈

| 类别 | 选型 |
|---|---|
| 语言 | Python 3.14（`pyproject.toml` 中 `requires-python >= 3.14`） |
| Agent 框架 | `deepagents`（`create_deep_agent`）、`langchain`、`langgraph` |
| 本地 Agent 服务 | `langgraph-cli[inmem]`（`langgraph dev`，Agent Protocol + LangGraph Studio） |
| 客户端调用 | `langgraph_sdk`（`main.py` 通过 SDK 调用 server 上的 `supervisor`） |
| 大模型 | OpenAI 兼容接口，默认 `deepseek:deepseek-v4-flash`（通过 `.env` 的 `MODEL` 可替换） |
| 联网搜索 | `langchain-tavily`（`TavilySearch`，仅在 `market-researcher` 上启用） |
| 追踪调试 | LangSmith（Tracing、耗时、Token、成本） |
| 配置管理 | `python-dotenv`（`.env`，不入库） |
| 依赖与锁 | `uv`（`pyproject.toml` / `uv.lock`） |

---

## 四、本地环境搭建

### 4.1 环境要求

- Python 3.14
- [uv](https://docs.astral.sh/uv/)（推荐，仓库已带 `uv.lock`）
- 可访问 DeepSeek（或其它 OpenAI 兼容接口）与 Tavily API 的网络
- 可选：LangSmith 账号与 API Key（用于查看 trace）

### 4.2 安装依赖

在项目根目录执行：

```powershell
uv sync
```

按 `pyproject.toml` 创建 `.venv` 并安装全部依赖。后续命令中的 `.venv\Scripts\python.exe` 即虚拟环境里的 Python，避免误用全局 Python（全局环境没有项目依赖）。

### 4.3 配置环境变量

```powershell
Copy-Item .env.example .env
```

编辑 `.env`，至少填写：

| 变量 | 说明 |
|---|---|
| `MODEL` | 模型，格式 `provider:model`，默认 `deepseek:deepseek-v4-flash` |
| `DEEPSEEK_API_KEY` | DeepSeek 的 API Key（`MODEL` 以 `deepseek:` 开头时使用） |
| `OPENAI_API_KEY` / `OPENAI_BASE_URL` | 使用其它 OpenAI 兼容服务时填写（与 `MODEL` 的 provider 对应） |
| `TAVILY_API_KEY` | Tavily 搜索 API Key（子 Agent 联网调研必需） |
| `LANGSMITH_TRACING` | 是否开启追踪：`true` / `false` |
| `LANGSMITH_API_KEY` | LangSmith API Key（开启追踪时填写） |
| `LANGSMITH_PROJECT` | 追踪项目名（与 Agent 寻址二选一） |
| `LANGSMITH_AGENT_ID` / `LANGSMITH_AGENT_ENVIRONMENT` | 按 Agent 寻址（与 `LANGSMITH_PROJECT` **二选一**，同时设置会导致 trace 不上报） |

注意：`.env` 已在 `.gitignore` 中，不会提交；不要把真实 Key 写入代码或文档。

---

## 五、项目运行指南

### 5.1 启动本地 Agent Protocol 服务（终端 1）

PowerShell：

```powershell
$env:PYTHONUTF8 = "1"
.venv\Scripts\langgraph.exe dev --no-browser --no-reload --port 2024 --n-jobs-per-worker 4
```

Git Bash：

```bash
PYTHONUTF8=1 .venv/Scripts/langgraph dev --no-browser --no-reload --port 2024 --n-jobs-per-worker 4
```

说明：

- `PYTHONUTF8=1`：Windows 中文环境下 `langgraph_api` 读取自带 OpenAPI 文件偶发 GBK 解码错误，加此变量强制 UTF-8
- `--n-jobs-per-worker 4`：**必须**。默认单 worker 并发为 1，Supervisor 运行期间异步子 Agent `content-writer` 会一直排队 pending
- `--no-reload`：关闭热重载，避免运行中写入 `outputs/` 触发重启
- 启动成功的标志：日志出现 `API: http://127.0.0.1:2024` 与并发参数（`max=4`）

可选验证服务已注册两个图：

```powershell
curl.exe -X POST http://127.0.0.1:2024/assistants/search -H "Content-Type: application/json" -d "{}"
```

应能看到 `supervisor` 和 `content_writer`。

也可以打开终端打印的 Studio 地址，在浏览器里选 `supervisor` 图直接调试。

### 5.2 运行客户端生成报告（终端 2）

```powershell
.venv\Scripts\python.exe main.py "Notion"
```

- 不传参数默认调研 `Linear`
- 运行时间约 1 分钟；结束后终端打印报告保存路径与 `用时: xx.xs`
- 报告保存到 `outputs/<产品小写>-gtm-report.md`，若同名已存在则自动使用 `-v2`、`-v3` 后缀，不覆盖旧稿
- 若 server 不在默认地址，可设置环境变量 `LANGGRAPH_URL`，例如 `$env:LANGGRAPH_URL="http://127.0.0.1:2025"`

### 5.3 运行流程

1. server 读取 `langgraph.json`，注册 `supervisor`（`supervisor.py:graph`）和 `content_writer`（`subagents/content-writer/graph.py:graph`）
2. `main.py` 通过 `langgraph_sdk` 新建 thread，向 `supervisor` 发送产品名
3. Supervisor 按 `AGENTS.md` 工作流执行：
   - 用 `task` 工具同步委派 `market-researcher` → 调用 `tavily_search` 调研 3 个竞品并返回带来源的结构化结果
   - 用 `start_async_task` 启动 `content-writer` 写落地页文案，随后继续写 GTM 策略与 SEO
   - 用 `check_async_task` 取回异步成稿，整合四板块
   - 读取 `skills/content-review/SKILL.md` 自检并修正后再输出
4. `main.py` 取最终正文写入 `outputs/`
5. 若开启 LangSmith Tracing，可在 smith.langchain.com 查看本次运行的 Trace（Supervisor 内的 `task`/`tavily_search` 调用、`content_writer` 独立 run、Latency/Tokens/Cost）

---

## 六、一次完整演示流程

> 约 5 分钟，适合向他人展示项目全貌。

1. **启动服务**：按 5.1 启动 `langgraph dev`（终端 1），确认 `API: http://127.0.0.1:2024`
2. **运行示例**：终端 2 执行 `.venv\Scripts\python.exe main.py "Notion"`，等待约 1 分钟
3. **查看报告**：打开新生成的 `outputs/notion-gtm-report-v4.md`（或对应版本号），重点看：
   - 第一行 H1 标题
   - 板块一竞品表的来源 URL（可点击核对官网 pricing）
   - 板块三全英文落地页文案（由异步 `content-writer` 生成）
   - 板块四 10 条英文 SEO query
   - 末尾的质检自检备注
4. **查看 Trace**（若开启 LangSmith）：找到最新 Supervisor run，观察 `task` → `market-researcher` → `tavily_search` 的嵌套调用，以及 `content_writer` 独立 run 的并行耗时与 Token 用量
5. **介绍验收闭环**：打开 `evals/README.md`、`evals/results.md`，说明 5 条固定用例、7 项检查清单、错误归因、改 prompt 后重跑对比的过程；可举 2–3 个已修复的真实问题（单 worker 导致异步任务 pending、格式违规加检查项后重跑通过、自检修正落地页把付费档功能写成免费档）

---

## 七、验收（evals）说明

- 固定测试用例：`evals/test-cases.md`（Linear / Notion / AI meeting note taker / Raycast / CRM for freelancers）
- 验收流程与 7 项检查清单：`evals/README.md`
- 结果、错误归因、已知限制：`evals/results.md`

当前最终交付结果摘要：5 条用例形式检查 35/35 通过（5/5），平均耗时约 62 s，Token 合计约 971K；人工抽查另发现 3 处轻微问题并已记录为已知限制。

---

## 八、常见问题排查

| 现象 | 原因与处理 |
|---|---|
| `ModuleNotFoundError: No module named 'dotenv'` | 用了全局 Python；请用 `.venv\Scripts\python.exe main.py` |
| 启动 server 报 `UnicodeDecodeError: 'gbk' codec...` | 设置 `$env:PYTHONUTF8="1"` 后再启动 |
| `Port 2024 is already in use` | 杀占用进程：`Get-NetTCPConnection -LocalPort 2024 -State Listen \| ForEach-Object { Stop-Process -Id $_.OwningProcess -Force }`；或换 `--port 2025` 并用 `LANGGRAPH_URL` 指向新端口 |
| 异步 `content-writer` 一直 pending、板块三写生成失败 | server 未加 `--n-jobs-per-worker 4`，单 worker 无法并行 |
| 客户端连不上或超时 | 确认终端 1 的 server 仍在运行、端口与 `LANGGRAPH_URL` 一致 |
| 没有联网搜索结果 / 报告顶部有未联网声明 | 检查 `TAVILY_API_KEY` 是否有效、网络能否访问 Tavily；必要时重试 |
| 想换模型 | 改 `.env` 的 `MODEL` 与对应 Key，无需改代码 |

---

## 九、已知限制

- **运行形态**：本地 `langgraph dev` + `main.py`（SDK 客户端）+ LangSmith Tracing 已验证；未做 `mda / managed-deepagents` 托管部署
- **无自动化单元/集成测试**：目前为 5 条人工端到端验收（7 项清单），无 pytest 用例
- **输入参数**：仅支持产品名/关键词，暂不支持可选的「目标市场 / 产品简介」
- **验收遗留轻微问题**：Coda/Superhuman Docs 新旧定价冲突、Fireflies 免费档 AI 摘要描述与官网不一致、LaunchBar/Raycast 价格待复核
- **成本数据**：C1 有成本记录（$0.01212），C2–C5 的美元成本待补齐
- **免责声明**：报告由大模型生成，定价与功能信息可能过时，正式使用请以各产品官网为准
