# gtm-research-agent

输入一个海外产品或关键词，自动输出 **竞品分析 + GTM 策略 + 落地页文案初稿 + SEO 选题** 的 GTM 调研 Agent。

基于 [Deep Agents](https://docs.langchain.com/oss/python/deepagents/) 框架（`create_deep_agent`）开发，使用 OpenAI 兼容接口调用大模型，接入 Tavily 搜索做竞品调研，并用 LangSmith 做运行追踪。项目内容为原创，参考了 Deep Agents 的框架用法与官方文档。

架构：主 Agent（Supervisor）负责策划与整合，通过 `task` 工具委派同步子 Agent `market-researcher` 做竞品调研（搜索工具 `tavily_search` 只挂在它上面）；再通过 `start_async_task` 启动异步子 Agent `content-writer` 在后台写落地页文案，自己继续做 GTM 策略与 SEO，最后 `check_async_task` 取回成稿整合。

Supervisor 和 `content-writer` 都注册在本地 `langgraph dev` Agent Protocol 服务上（`langgraph.json`），`main.py` 作为客户端通过 `langgraph_sdk` 调用 Supervisor；也可以直接在 LangGraph Studio 里调试。

> 运行形态说明：本项目定位为求职作品集 / 实习项目，**已验证本地 `langgraph dev` + `main.py`（SDK 客户端）+ LangSmith Tracing**；**未采用 `mda` / `managed-deepagents`（LangSmith 托管部署）**，项目依赖与配置中也不包含部署相关包。

## 输出内容

一份 Markdown 报告包含 4 个板块：

1. **竞品对比表**：3 个直接竞品 × 定位 / 核心卖点 / 定价 / 目标用户
2. **GTM 策略建议**：定位建议、定价策略、3 个获客渠道
3. **落地页文案初稿**：H1、H2、3 个卖点、CTA
4. **SEO 选题**：10 个带用户意图说明的搜索词

> 防瞎编：竞品调研通过 Tavily 搜索真实网页，表格附来源 URL；查不到的信息标注 `[推测/需核实]`，不编造具体数字。若搜索失败则在报告开头声明“基于模型训练数据，可能过时”。

## 目录结构

```
gtm-research-agent/
├── AGENTS.md                             # Supervisor 的角色、工作流程、输出格式、防瞎编规则
├── supervisor.py                         # Supervisor 图：create_deep_agent + 注册两个子 Agent
├── langgraph.json                        # 本地 Agent Protocol 服务配置（注册 supervisor / content_writer）
├── skills/
│   └── content-review/SKILL.md           # 主 Agent 的输出前质检清单（语言/格式/来源/一致性/数量）
├── subagents/
│   ├── market-researcher/
│   │   ├── AGENTS.md                     # 同步调研子 Agent 的职责与输出格式
│   │   └── skills/analyze-market/SKILL.md # 调研方法
│   └── content-writer/
│       ├── AGENTS.md                     # 异步内容写手的角色与成稿格式
│       └── graph.py                      # 内容写手的图入口（create_agent）
├── outputs/                              # 运行生成的报告
├── evals/                                # 验收闭环：固定测试用例、检查清单、验收记录与错误归因
├── main.py                               # 客户端：用 langgraph_sdk 调 server 上的 supervisor → 打印 → 保存报告
├── pyproject.toml / uv.lock              # 依赖声明与锁定
├── .env.example                          # 环境变量模板
├── .gitignore
└── README.md
```

## 快速开始

### 1. 安装依赖

项目使用 `uv` 管理依赖（已生成 `.venv`）：

```bash
uv sync
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env`，填入自己的 Key：

```bash
cp .env.example .env
```

`.env` 至少需要：

| 变量 | 说明 |
|------|------|
| `MODEL` | 模型名，格式 `provider:model`，如 `deepseek:deepseek-v4-flash` |
| `DEEPSEEK_API_KEY` | 使用 `deepseek:` 开头的模型时必填 |
| `OPENAI_API_KEY` / `OPENAI_BASE_URL` | 改用 OpenAI 兼容服务（OpenAI、通义等）时填写 |
| `LANGSMITH_TRACING` / `LANGSMITH_API_KEY` | 开启 LangSmith 追踪时填写 |
| `LANGSMITH_AGENT_ID` + `LANGSMITH_AGENT_ENVIRONMENT` **或** `LANGSMITH_PROJECT` | 追踪归属，二选一，不能同时设置 |
| `TAVILY_API_KEY` | 子 Agent 的网页搜索工具 `tavily_search` 使用 |

### 3. 运行

需要**两个终端**，顺序不能反：先起 server，再跑客户端。

**终端 1：启动本地 Agent Protocol 服务（保持运行）**

```bash
PYTHONUTF8=1 .venv/Scripts/langgraph dev --no-browser --no-reload --port 2024 --n-jobs-per-worker 4
```

- `PYTHONUTF8=1` 必须加：Windows 默认 GBK 编码，`langgraph_api` 读自带 openapi.json 时会报 `UnicodeDecodeError: 'gbk' codec can't decode`；该变量强制 Python 用 UTF-8
- `--n-jobs-per-worker 4` 必须加：默认单 worker 只能并发跑 1 个任务，Supervisor 运行期间 content-writer 会一直排队（pending）无法并行；设成 4 后异步子 Agent 才能真正后台运行
- 如果提示 `Port 2024 is already in use`，说明旧 server 还在跑：关掉对应终端，或 `netstat -ano | grep ":2024 " | grep LISTEN` 找到 PID 后 `taskkill //F //PID <PID>`；也可换端口 `--port 2025` 并用 `LANGGRAPH_URL=http://127.0.0.1:2025 .venv/Scripts/python.exe main.py` 指定客户端地址
- 依赖 `langgraph-cli[inmem]`（已安装，缺失时执行 `uv add "langgraph-cli[inmem]"`）
- 服务起来后 `http://127.0.0.1:2024/docs` 可看 API 文档；终端会打印 Studio 地址，可直接在 Studio 里选 `supervisor` 图对话调试

**终端 2：运行客户端**

```bash
.venv/Scripts/python.exe main.py
# 或指定产品/关键词（不传默认 Linear）
.venv/Scripts/python.exe main.py "Notion"
```

（Git Bash / Windows；macOS/Linux 下为 `.venv/bin/python main.py`）

运行时会：
1. server 读取 `langgraph.json`，注册两个图：`supervisor`（`supervisor.py:graph`）和 `content_writer`（`subagents/content-writer/graph.py:graph`）
2. `main.py` 用 `langgraph_sdk` 调 server 上的 `supervisor`，传入产品名
3. Supervisor 委派同步子 Agent `market-researcher`（带 Tavily 搜索）做竞品调研 → 用 `start_async_task` 后台启动 `content-writer` 写落地页文案 → 同时写 GTM 策略与 SEO → `check_async_task` 取回成稿 → 输出完整报告
4. `main.py` 把最终正文保存到 `outputs/<产品小写>-gtm-report.md`（已存在则自动用 `-v2`、`-v3` 后缀，不覆盖旧稿）

## 配置说明

- **换模型**：只改 `.env` 里的 `MODEL`（以及对应 Key），代码不用动
- **Agent 行为**：改 `AGENTS.md`（角色、流程、输出格式、防瞎编规则）
- **子 Agent 技能**：在 `subagents/market-researcher/skills/<技能名>/SKILL.md`，需要 YAML frontmatter（`name` 必须和目录名一致，`description` 说明何时使用）

## 面试演示材料

- `docs/interview-demo.md`：一页架构图（Mermaid + 纯文本版）、5 分钟演示脚本（起 server → 跑 Notion → 看 trace → 讲 evals 闭环）、高频追问回答与兜底方案

## 验收（evals）

- 固定测试用例：`evals/test-cases.md`（C1–C5：Linear / Notion / AI meeting note taker / Raycast / CRM for freelancers）
- 验收流程与 7 项检查清单：`evals/README.md`
- 每轮结果、错误归因与改进记录：`evals/results.md`（含第二轮 4 条 prompt 修正后的重跑记录）

流程：起本地 server → `.venv\Scripts\python.exe main.py "<用例>"` → 按 7 项清单 + 人工抽查来源 URL 打分 → 记录耗时（终端 `用时` 或 LangSmith）/ token（LangSmith trace）→ 归因改 prompt → 重跑同一批用例

## 路线图

- [x] 第一阶段：主 Agent 本地跑通
- [x] 第二阶段 1/2：拆出同步调研子 Agent `market-researcher` + 子技能 `analyze-market`
- [x] 第二阶段 2/2：接入 Tavily 网页搜索工具（`tavily_search` 只挂在子 Agent 上）
- [x] 第二阶段 3/3：异步子 Agent `content-writer`（本地 Agent Protocol 服务 + `AsyncSubAgent`）
- [x] 第二阶段（续）：内容检查技能 `skills/content-review/SKILL.md`（输出前自检并修正）
- [x] 人工验收闭环：`evals/` 固定测试题 + 验收清单 + 错误归因（C1–C5 已跑，第二轮重跑完成）
- [x] 第三阶段（本地版）：LangSmith trace 检查、5 条固定测试集验收与错误归因（C3–C5 token/成本待补）
- [x] 第三阶段结论：**不采用 mda / LangSmith 托管部署**（本地 `langgraph dev` + SDK 客户端已覆盖演示、调试与验收；`managed-deepagents` 未作为项目依赖，也未保留部署配置）

## 已知限制与未完成项

- **未采用生产部署**：按项目定位（求职作品集 / 实习项目）不做 `mda / managed-deepagents` 托管部署；本地 `langgraph dev` + `main.py`（SDK 客户端）+ LangSmith Tracing 已验证
- **无自动化单元 / 集成测试**：目前仅有 5 条人工端到端验收（7 项形式检查 35/35 通过，平均耗时 62.0s），无 pytest 用例与覆盖率
- **输入参数**：`main.py` 只支持传产品名/关键词，尚未支持可选的「目标市场 / 产品简介」
- **验收遗留的 3 处轻微问题**（详见 `evals/results.md` 已知限制）：
  - C2：Coda（现 Superhuman Docs）定价新旧口径冲突，待人工复核
  - C3：Fireflies 卖点仍写免费档无限 AI 摘要，与官网 Free 档 Limited 冲突
  - C4：LaunchBar 官网 order 页价格仍标 `[需核实]`；Raycast 自身档位数字与抽查不一致，待复核
- **成本数据**：C1 有成本（$0.01212），C2–C5 的 token 已记录但美元成本待从 LangSmith 补齐

## 免责声明

报告内容由大模型生成，定价、功能等信息可能存在过时或偏差，正式使用前请以各产品官网为准。
