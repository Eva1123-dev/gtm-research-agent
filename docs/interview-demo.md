# 面试演示材料：gtm-research-agent

> 适用场景：增长实验 / AI Agent 自动化岗位面试，5 分钟现场演示 + 追问。
> 一句话定位：**输入一个海外产品或关键词，多 Agent 协作自动产出竞品分析 + GTM 策略 + 落地页文案初稿 + SEO 选题，并带来源可追溯与验收闭环。**

---

## 一、一页架构图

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

**纯文本版（Mermaid 不渲染时用）**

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

**一句话讲清设计取舍**：
- 搜索工具只挂在 `market-researcher` 上，主 Agent 不联网 — 调研与策略分离，主上下文只接收结论，不被搜索结果占满；
- `content-writer` 走真正的异步子 Agent（独立图 + 独立 thread），主 Agent 启动后继续写 GTM/SEO，最后 `check_async_task` 取回整合；
- 输出前用 `content-review` skill 自检，发现错误直接修正后再输出。

---

## 二、演示前准备（提前 2 分钟）

1. 打开两个 PowerShell 窗口，工作目录都切到项目根目录 `D:\Projects\gtm-research-agent`
2. 确认 `.env` 里有 `MODEL`、`DEEPSEEK_API_KEY`、`TAVILY_API_KEY`、LangSmith 相关变量（**不要投屏 `.env`**）
3. 可选：提前跑一次 `outputs/` 留底（现场网络/API 有波动时用现有报告兜底）

---

## 三、演示脚本（约 5 分钟）

### 第 0 步：开场（30 秒）

> 讲稿：
> "这是一个 GTM 调研 Agent。输入一个海外产品或关键词，它自动产出竞品对比、GTM 策略、落地页文案和 SEO 选题四块内容。我想重点演示三个东西：**多 Agent 编排（同步 + 异步子 Agent）**、**来源可追溯与内容质检**、以及**带错误归因的人工验收闭环**。"

### 第 1 步：起本地 server（40 秒）

窗口 1（PowerShell）：

```powershell
$env:PYTHONUTF8 = "1"
.venv\Scripts\langgraph.exe dev --no-browser --no-reload --port 2024 --n-jobs-per-worker 4
```

讲解要点：
- `langgraph.json` 注册了两个图：`supervisor` 和 `content_writer`
- 必须加 `--n-jobs-per-worker 4`：默认单 worker 并发为 1，异步子 Agent 会一直 pending（这是验收时真实踩过的坑，后面 evals 会讲）
- 看到 `API: http://127.0.0.1:2024` 和 `max=4` 即可

（可选验证：`curl -X POST http://127.0.0.1:2024/assistants/search -H "Content-Type: application/json" -d '{}'` 能看到 `supervisor` 和 `content_writer`）

### 第 2 步：跑 Notion 用例（约 60 秒）

窗口 2：

```powershell
.venv\Scripts\python.exe main.py "Notion"
```

讲解要点（等结果时可以指着终端/目录说）：
- `main.py` 是纯客户端，用 `langgraph_sdk` 调 server 上的 `supervisor`
- 已有 `notion-gtm-report-v3.md`，所以这次会自动落成 `notion-gtm-report-v4.md` —— **重名避让是代码里写死的，防止覆盖旧验收稿**
- 等待期间可以切到 LangSmith 页面准备看 trace

### 第 3 步：看输出报告（50 秒）

打开新生成的 `outputs/notion-gtm-report-v4.md`，快速指四处：
1. 第一行 H1 `# Notion GTM 调研报告`
2. 板块一：3 个竞品 + 来源列是可点的官网 pricing URL
3. 板块三：**英文**落地页文案（来自异步 `content-writer`）
4. 板块四：10 条单个英文 query + 意图说明
5. 末尾自检备注：说明 `content-review` 真的执行了

### 第 4 步：看 LangSmith Trace（60 秒）

打开 smith.langchain.com → Tracing → 找到刚生成的最新 Supervisor run：

讲解要点：
- 顶层 `supervisor` trace 里能看到 `task` 工具调用 → `market-researcher`（嵌套在同一条 trace 里）→ 多次 `tavily_search`（约 8 次）→ 返回来源 URL
- `content_writer` 是**独立的一条 run/thread**（异步子 Agent），和 Supervisor 并行，几秒完成
- 在 run 顶部看 **Latency / Tokens / Cost**（对应 evals 总表的数字）
- 强调：这不是黑盒，每一步模型调用、工具入参、耗时和成本都能定位

### 第 5 步：讲 evals 验收闭环（70 秒）

打开 `evals/results.md` / `evals/README.md`，讲这套闭环：

> "我没有停在'能跑'。我设计了 5 个固定用例（Linear / Notion / AI meeting note taker / Raycast / CRM for freelancers），每条按 7 项清单人工验收 + 抽查来源 URL，记录耗时、Token、错误类型，然后改 prompt/skill 再重跑同一批用例。"

讲 3 个真实案例（面试最有说服力）：

| 问题 | 根因 | 改动 | 结果 |
|---|---|---|---|
| 异步 `content-writer` 一直 pending，板块三写成"生成失败" | `langgraph dev` 默认单 worker 并发 1 | 启动加 `--n-jobs-per-worker 4` | 并行运行约 5s 完成 |
| Notion v1 在竞品表后多写 5 条大段评论（格式违规） | 质检清单没单列这条 | `content-review/SKILL.md` 格式项补充规则 | 重跑通过 7/7 |
| 落地页把 Business 档的 Triage/Code Intelligence 写成免费档功能 | 文案概括未与定价栏交叉核对 | content-review 增加卖点档位一致性检查 | 自检修正 |

再主动交代现状（诚实加分）：
- 5/5 用例形式检查 35/35 通过，平均耗时约 62s，Token 合计约 971K（C1 成本约 $0.012）
- 人工抽查还留了 3 处轻微问题（Coda 新旧价冲突、Fireflies 免费档 AI 摘要、LaunchBar/Raycast 价格待复核），已写进 README 的「已知限制」而不是藏起来
- 未做生产部署（`mda`），因为项目定位是作品集；本地 `langgraph dev` + SDK 客户端 + LangSmith Tracing 已完整验证

### 第 6 步：收尾（20 秒）

> "总结：架构上是 Supervisor + 同步调研 + 异步内容 + Skill 质检；工程上可本地复现、Trace 可查、验收有数据和错误归因；待改进项也明确列出。代码和 evals 都在 GitHub。"

---

## 四、高频追问 & 回答要点

| 问题 | 回答要点 |
|---|---|
| 为什么搜索工具只给子 Agent，不给主 Agent？ | 职责分离；子 Agent 独立上下文消化搜索结果，主 Agent 只拿结论写策略，上下文不被网页摘要占满；Trace 里也好定位是调研环节出错还是策略环节出错 |
| 为什么用异步子 Agent，同步不行吗？ | 内容生成与 GTM/SEO 无依赖，可并行；异步是 `AsyncSubAgent` 独立图 + 独立 thread，主 Agent `start_async_task` 后继续工作，`check_async_task` 取回结果，更接近真实生产里的解耦 |
| 怎么防止模型瞎编？ | 三层：调研阶段强制 Tavily 搜索 + 来源 URL；AGENTS/SKILL 规定查不到标 `[需核实]`、品牌更名/计费口径规则；输出前 content-review 自检（来源、一致性、档位限定、SEO 年度词等） |
| 怎么量化效果？ | `evals/` 5 个固定用例 × 7 项清单 + 人工抽查来源 URL + 耗时/Token/成本 + 错误标签归因，改完 prompt 重跑同一批用例对比 |
| 成本怎么样？ | 一次完整调研约 60s、约 200K tokens 级别（C1 约 $0.012，用 DeepSeek 价格），产品定价策略里成本可算账 |
| 为什么不做生产部署？ | 作品集定位；本地 Agent Protocol 服务 + SDK 调用已覆盖演示与调试；`mda / managed-deepagents` 迁移成本和运维收益不匹配，已明确记为不采用 |
| 如果继续做，下一步是什么？ | 补 pytest 冒烟测试（重名避让/图构建/skill frontmatter）；支持可选 `--market/--brief` 输入；把 3 处遗留问题第三次重跑收口；需要上线时再接 `mda` |

---

## 五、兜底方案

- **server 起不来**：先看 2024 端口占用，PowerShell 用 `Get-NetTCPConnection -LocalPort 2024 -State Listen | ForEach-Object { Stop-Process -Id $_.OwningProcess -Force }`；不行换 `--port 2025` 并设置 `$env:LANGGRAPH_URL="http://127.0.0.1:2025"` 再跑 `main.py`
- **Tavily / 模型网络慢或报错**：直接打开已有的 `outputs/notion-gtm-report-v3.md` 和 LangSmith 历史 trace 讲解，再口头说明实时演示的耗时与降级规则（工具失败会声明"未联网"）
- **忘了某条命令**：README 有完整启动步骤与配置说明；`evals/results.md` 有全部数字与错误归因
