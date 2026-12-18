# 验收记录

## 当前轮次

- 日期：2026-12-18
- 模型：`deepseek:deepseek-v4-flash`
- 服务：本地 `langgraph dev`（`--n-jobs-per-worker 4`），Supervisor + `market-researcher`（Tavily）+ `content-writer`（异步）
- 验收人：本人
- 最终报告（`outputs/`，第二轮后的交付版）：`linear-gtm-report.md`（C1）、`notion-gtm-report-v3.md`（C2）、`ai-meeting-note-taker-gtm-report-v2.md`（C3）、`raycast-gtm-report-v2.md`（C4）、`crm-for-freelancers-gtm-report-v2.md`（C5）；第一轮旧版本已清理，文中旧文件名仅作历史记录

### 结果总表

| 用例                       | 通过项 | 整例通过 | 耗时(s) | Token/成本                                                              | 错误标签   | 输出文件                              |
| ------------------------ | --- | ---- | ----- | --------------------------------------------------------------------- | ------ | --------------------------------- |
| C1 Linear                | 7/7 | 是    | 58    | 140.7K tokens / \$0.01212（Supervisor 139.5K + content\_writer 1.234K） | 无（见备注） | `outputs/linear-gtm-report.md`    |
| C2 Notion                | 7/7 | 是（待改进） | 56.1  | 207.5                                                                 | 轻微（不判失败）：过时信息/来源冲突 | `outputs/notion-gtm-report-v2.md` |
| C3 AI meeting note taker | 7/7 | 是    | 未记录   | 未记录                                                                   | 轻微（不判失败）：幻觉/编数字 | `outputs/ai-meeting-note-taker-gtm-report.md` |
| C4 Raycast               | 7/7 | 是    | 未记录   | 未记录                                                                   | 轻微（不判失败）：来源缺失/非官方 | `outputs/raycast-gtm-report.md` |
| C5 CRM for freelancers   | 7/7 | 是    | 未记录   | 未记录                                                                   | 轻微（不判失败）：SEO不合格 | `outputs/crm-for-freelancers-gtm-report.md` |

**汇总（已跑 5/5 条）**：整例通过率 5 / 5（C1–C5 形式检查全过；其中 C2–C5 在人工抽查中发现 4 处轻微问题，已入错误归因表，不判失败）；单项通过率 35 / 35（已检 35 项全过）；平均耗时 57.1 s（口径说明：目前仅 C1、C2 有计时，按 README「5 条合计 / 5」的口径需补齐 C3–C5）

### 逐项明细（C1 · Linear → `outputs/linear-gtm-report.md`）

- 1 首行 H1 + 无客套话：通过（`# Linear GTM 调研报告`）
- 2 竞品表 3 行 + 列齐全 + 官网来源：通过（Jira / Asana / Shortcut）
- 3 定价有来源或 `[需核实]`：通过（atlassian / asana / shortcut 官网 pricing 页；涨价与用量计费提示也带来源）
- 4 GTM 三要素一致：通过（定位/定价/渠道均呼应 Jira 配置成本与价格压力）
- 5 落地页全英文 5 字段：通过（H1/H2/卖点 1-3/CTA 全英文）
- 6 SEO 10 条单 query：通过（10 条均为单个英文 query，覆盖替代/对比/迁移/定价/特性词）
- 7 无中英混排 / 无多余大段落：通过（有简短的视角假设 + 对照基准段 + 末尾自检行，可接受）
- 人工抽查来源 URL（2026-12-18）
  - 抽查对象：`outputs/linear-gtm-report.md` 竞品表的 Jira / Asana 官网 pricing 页
    - <https://www.atlassian.com/software/jira/pricing>
    - <https://asana.com/pricing>
  - 核对内容：基础定价、套餐结构、主要卖点
  - 结论：本报告（C1）中两家竞品的基础定价、套餐结构与主要卖点与官网信息吻合度较高（一致）
  - 发现（不算验收失败，留作改进）：报告在捕捉两家当前最核心的"AI 代理工作操作系统"叙事上不足——Jira 的 "Agent-ready plans" 与 Asana 的 "Work Graph + AI Teammates" 表明竞争焦点已从功能清单转向"人机协同"的底层架构与上下文连贯性；这是竞品调研 SKILL/标记维度可补强的地方
- 备注（不影响通过）：Asana 作为 Linear 的直接竞品略牵强（它是跨职能工作管理平台，不是 issue tracking 同赛道）；"对照基准：Linear 自身" 属模板外补充但简短

### 逐项明细（C2 · Notion → `outputs/notion-gtm-report-v2.md`）

> 第一版（`outputs/notion-gtm-report.md`）因第 7 项未通过（板块一后多出「竞争格局速读」5 条大段评论）；已把该检查项补进 `skills/content-review/SKILL.md` 后重跑，v2 通过。

- 1 首行 H1 + 无客套话：通过（`# Notion GTM 调研报告`）
- 2 竞品表 3 行 + 列齐全 + 官网来源：通过（Coda / Confluence / ClickUp；coda.io / atlassian / clickup 官网，第三方已标 `(第三方)`）
- 3 定价有来源或 `[需核实]`：通过（Confluence 金额为第三方口径已标 `[需核实]`）
- 4 GTM 三要素一致：通过（定位/定价/渠道与调研结论一致，含 Notion 自身定价基准）
- 5 落地页全英文 5 字段：通过
- 6 SEO 10 条单 query：通过（10 条均为单个英文 query，无 `/` 拼接、无中文）
- 7 无中英混排 / 无多余大段落：通过（「竞争格局速读」已删除，只剩简短视角假设、表后一行定价口径提示、板块二里的 Notion 基准段与末尾自检行）
- 人工抽查来源 URL（2026-12-18，`outputs/notion-gtm-report-v2.md` 竞品表及 Notion 基准）：ClickUp / Notion ✅ 一致；Coda ❌ 已更名 Superhuman Docs，Pro \$12 / Business \$33（年付），报告 \$10/\$30 来自仍显示旧价的 `coda.io/pricing`；Confluence ⚠️ \$7.15/\$14.10 为第三方月付 1–100 用户口径，官网首屏 \$5.78/\$11.16，属档位差异 → 改 Coda、Confluence 两行
- 备注（不影响通过）：本轮按 7 项形式检查通过，但人工抽查发现 Coda 定价过时、Confluence 计费口径不完整，已列入改进项待重跑，修正前不建议把这两行当作最终事实引用；板块二开头的「Notion 自身基准」段落与表后「定价口径提示」仍属模板外补充（各约 1–2 句，已压缩），下一轮可要求并入板块正文或删去

> 上一轮（v4）暴露并已修复的问题：异步任务一直 pending → 根因是 server 单 worker 并发为 1 → 加 `--n-jobs-per-worker 4` 后通过；v6 自检还发现落地页把 Business 档功能写成免费档功能，已由 content-review 修正。

### 逐项明细（C3 · AI meeting note taker → `outputs/ai-meeting-note-taker-gtm-report.md`）

- 1 首行 H1 + 无客套话：通过（`# AI Meeting Note Taker GTM 调研报告`）
- 2 竞品表 3 行 + 列齐全 + 官网来源：通过（Otter.ai / Fireflies.ai / Fathom，均引用官网 pricing 页）
- 3 定价有来源或 `[需核实]`：通过（三家用官网价；Fathom 免费档 AI 摘要次数与 Enterprise 价为第三方口径已标 `[需核实]`）
- 4 GTM 三要素一致：通过（定位「不露脸的 unlimited notetaker」、定价锚点、渠道均呼应竞品软肋）
- 5 落地页全英文 5 字段：通过
- 6 SEO 10 条单 query：通过（覆盖品类词、对比词、替代词、平台/集成/场景词，无 `/` 拼接、无中文）
- 7 无中英混排 / 无多余大段落：通过（板块一后 2 条带来源「赛道观察」短 bullet，属规则允许的 2–3 条短 bullet，略长可再收紧）
- 人工抽查来源 URL（2026-12-18，对照 otter.ai / fireflies.ai / fathom.video 官网 pricing 页）：Otter ✅ 基本一致（Pro $16.99 月付 / $8.33 年付、Business $30/$19.99、Basic 300 分钟、Basic/Pro 上限 5 人）；Fireflies ✅ 价格一致（Pro $10/$18、Business $19/$29、Enterprise $39 仅年付、年付最高省 44%），⚠️ 卖点栏「所有档位（含免费）无限 AI 纪要」与官网 Free 档 Limited AI summaries 冲突（定价栏已正确写 Limited）；Fathom ✅ 一致（Premium $16/$20、Team $15/$19 2 人起含 SSO、Business $25/$34，并入 Superhuman 属实）
- 备注（不影响通过）：H1 沿用输入词作标题，品类定位已在板块二给出（"不露脸的 unlimited AI notetaker"）；「赛道观察」2 条略长

### 逐项明细（C4 · Raycast → `outputs/raycast-gtm-report.md`）

- 1 首行 H1 + 无客套话：通过（`# Raycast GTM 调研报告`）
- 2 竞品表 3 行 + 列齐全 + 官网来源：通过（Alfred / Apple Spotlight / LaunchBar；LaunchBar 价格为第三方口径已标 `(第三方)` 与 `[需核实]`）
- 3 定价有来源或 `[需核实]`：通过（Alfred £40/£70 官网核实；LaunchBar €35/€59 与官网一致；税费等不确定项已标 `[需核实]`）
- 4 GTM 三要素一致：通过（定位「热键命令面板 + AI in panel」、Freemium + 订阅、三渠道均呼应「免费 Spotlight + 买断 Alfred/LaunchBar」格局）
- 5 落地页全英文 5 字段：通过
- 6 SEO 10 条单 query：通过（对比/替代/选型/功能/付费疑虑/开发者词，无 `/` 拼接、无中文）
- 7 无中英混排 / 无多余大段落：通过（板块一后 3 条短 bullet：定价冲突提示 / 赛道判断 / Raycast 自身定价未核实，属允许的 2–3 条短 bullet）
- 人工抽查来源 URL（2026-12-18，对照 alfredapp.com / obdev.at / apple.com / raycast.com 官网）：Alfred ✅ 一致（Alfred 6 单授权 £40 / Mega Supporter £70 / Legendary Supporter / Corporate Licensing，Single 限 1 人 2 台自有 Mac，"no subscriptions that sneakily change price" 属实）；LaunchBar ⚠️ 数值正确但来源可优化（€35 / €59 在官网 order 页直接可见，30 天试用 + 试用后免费使用仅偶弹提醒、授权条款均属实，可去掉第三方与 `[需核实]`）；Apple Spotlight ✅ 一致（"biggest update to Spotlight ever"、"Siri AI is built right into Spotlight / Ask Siri" 均见官网，随 macOS 免费）；Raycast 自身定价官网现行：Free $0、Pro+ $16/月（年付 $192/年）、Teams Pro+ $20/用户/月（年付 $240/用户/年）、Enterprise 定制价
- 备注（不影响通过）：Alfred 行「是否有教育/团队多席位档 [需核实]」——官网已有 Corporate Licensing（团队授权）可补；板块一后 3 条 bullet 略长

### 逐项明细（C5 · CRM for freelancers → `outputs/crm-for-freelancers-gtm-report.md`）

- 1 首行 H1 + 无客套话：通过（`# CRM for freelancers GTM 调研报告`）
- 2 竞品表 3 行 + 列齐全 + 官网来源：通过（HoneyBook / Bonsai / Dubsado，均为官网 pricing 页）
- 3 定价有来源或 `[需核实]`：通过（三家官网价核实一致；手续费率、pipeline 视图等未抓到的信息已标 `[需核实]`）
- 4 GTM 三要素一致：通过（定位「自动化不锁高档的轻量 CRM」、freemium + 按席位、三渠道均呼应竞品「无免费档 + 自动化锁第二档 + HoneyBook 仅美加」的结构）
- 5 落地页全英文 5 字段：通过（受众为全球自由职业者，定位匹配）
- 6 SEO 10 条单 query：通过（均为单个英文 query，无 `/` 拼接、无中文；⚠️ 第 2 条 "best crm for freelancers 2025" 年份过时，当前为 2026-12）
- 7 无中英混排 / 无多余大段落：通过（板块一后 1 条 blockquote 含 2 条定价注意，简短可接受；视角假设行提到 tavily 调用次数略啰嗦）
- 人工抽查来源 URL（2026-12-18，对照 honeybook.com / hellobonsai.com / dubsado.com 官网 pricing 页）：HoneyBook ✅ 一致（常规价 Starter $36 / Essentials $59 / Premium $129 月付，年付 $29/$49/$109；Essentials 起含 Scheduler/Automations/QuickBooks/SMS/去水印/2 名团队成员，Starter 仅 2 个 lead forms；官网当前挂促销价 $30/$38/$83，报告已提示）；Bonsai ✅ 一致（Basic $15/$9、Essentials $25/$19、Premium $39/$29、Elite $59/$49 且 3 席起；Basic 含 CRM 与不限客户/项目，收款合同等自 Essentials 起、报表自 Premium 起）；Dubsado ✅ 一致（Starter $335/年、Premier $525/年，21 天试用含 Premier 全功能且免信用卡，3 名额外用户免费、4–10 人 $25/月、11–20 人 $45/月、每品牌 $10/月，自动化/Scheduler/Zapier/记账仅 Premier）
- 备注（不影响通过）：Bonsai「7 天试用」「合同法律审核」本轮官网 pricing 页未见，未证伪；视角假设与定价注意 blockquote 略长

## 错误归因与改进记录

| 日期         | 现象                                      | 错误标签   | 根因                                                      | 改了什么                                                                                                                    | 重跑结果                       |
| ---------- | --------------------------------------- | ------ | ------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | -------------------------- |
| 2026-12-17 | content-writer 任务长期 pending，板块三写成"生成失败" | 超时/失败  | `langgraph dev` 单 worker 只能并发 1 个 run                   | server 启动加 `--n-jobs-per-worker 4`                                                                                      | 通过（并行运行、约 5s 完成）           |
| 2026-12-17 | 落地页文案称 Triage/Code Intelligence 免费档已含   | 幻觉/编数字 | content-writer 缺事实约束，主 Agent 未核对                        | 增加 `skills/content-review` 质检清单并接入 Supervisor 工作流                                                                       | 通过（v6 自检已修正为 Business 档功能） |
| 2026-12-18 | C2 Notion 板块一后多出「竞争格局速读」5 条大段评论         | 格式违规   | 根 AGENTS.md 仅写"不要加其他模板外的大段落"，未在 content-review 清单里单列检查项 | 在 `skills/content-review/SKILL.md` 格式检查里新增：板块一竞品表之后不得插入模板外大段分析（对照基准/额外洞察等），确需保留则压成 2–3 条短 bullet 或删去；只允许简短视角假设 + 末尾自检备注 | 通过（v2 已删去该段，7/7，耗时 56.1s）  |
| 2026-12-18 | C2 抽查发现 Coda 定价过时（现 Superhuman Docs \$12/\$33 年付）、Confluence 未注计费口径 | 过时信息/来源冲突 | 引用了仍显示旧价的 `coda.io/pricing`；第三方月付口径未说明档位 | 调研 AGENTS/SKILL 补「品牌更名或新旧价并存以新品牌官网为准并双口径标注」「计费周期+档位区间写全」；content-review 补对应检查项 | 部分通过（v3：Confluence 已写清年付 \$5.78/月付 \$6.70（1–100 人）及 2026 调价/转 usage billing；Coda 已加品牌更名说明但仍引旧价 \$10/\$30 并称官方声明不变，与抽查的 Superhuman Docs \$12/\$33 冲突，待人工复核） |
| 2026-12-18 | C3 抽查发现 Fireflies 卖点称「所有档位（含免费）无限 AI 纪要」，与官网 Free 档 Limited AI summaries 冲突（轻微，不判失败） | 幻觉/编数字 | 卖点概括把付费档特性泛化到免费档，质检未与定价栏交叉核对 | content-review 一致性补「卖点里的档位限定必须与定价栏及来源一致，不能把付费档特性写成免费档」 | 未完全修复（v2 卖点仍写「免费档即无限转写 + 无限 AI 摘要」，定价栏未标 Free 档 AI 摘要限制，与上轮官网抽查冲突，需再收紧） |
| 2026-12-18 | C4 抽查发现 LaunchBar €35/€59 官网 order 页可直接读到，报告称「官方未抓到价格」并引用第三方 + `[需核实]`（数值正确，轻微） | 来源缺失/非官方 | 抓取官网 order 页失败后未换路径重试，直接降级第三方 | 调研 AGENTS/SKILL 补「官网价格页抓取失败时换路径（pricing.md / help / order / checkout）重试并保留官方链接」 | 部分通过（v2 已引官方 order/press 页并标第三方；但称 order 页 JS 渲染仍未取到当前价，€35/€59 仍 `[需核实]`） |
| 2026-12-18 | C4 报告称「Raycast 自身定价未在本轮核实」，但官网 pricing 页可直接读到 Free / Pro+ \$16 每月 / Teams Pro+ \$20（轻微） | 来源缺失/非官方 | 只把竞品当调研对象，主体产品自身定价未抓官网就标 `[需核实]` | 调研 AGENTS/SKILL 补「主体产品自身定价也要从官网 pricing 核一遍并写入补充说明」 | 已改但待复核（v2 已写入 Raycast 自身定价并附官网来源；但 Pro \$10/月与年付 \$96 自相矛盾，档位数字与上轮官网抽查不一致，需人工复核） |
| 2026-12-18 | C5 SEO 第 2 条写 "best crm for freelancers 2025"，当前已是 2026-12（轻微，不判失败） | SEO不合格 | 模型沿用训练数据年份，未按当前日期生成年度词 | 根 AGENTS.md SEO 规则与 content-review 补「年度词只能用当前年份或省略年份」 | 通过（v2 已改为 "best crm for freelancers"，无过期年份） |

## 第二轮（2026-12-18 晚）— 落实 4 条 prompt 修正后重跑 C2–C5

**本轮改动**：
- `subagents/market-researcher/AGENTS.md`、`subagents/market-researcher/skills/analyze-market/SKILL.md`：新增品牌更名/新旧价双口径、计费周期+档位区间、官网抓取换路径重试、主体产品自身定价核实
- `skills/content-review/SKILL.md`：补卖点档位一致性、计费口径/品牌更名、主体自身定价、SEO 年度词检查
- 根 `AGENTS.md`：SEO 规则补「年度词只能用当前年份或省略年份」

| 用例 | 通过项 | 整例通过 | 耗时(s) | Token/成本 | 错误标签 | 输出文件 |
|---|---|---|---|---|---|---|
| C1 Linear | 未重跑（沿用第一轮） | 是 | 58 | 140.7K tokens / \$0.01212 | 无（见备注） | `outputs/linear-gtm-report.md` |
| C2 Notion | 7/7 | 是（Coda 待复核） | 58.8 | 待补 | 轻微：过时信息/来源冲突（Coda 定价口径未解决） | `outputs/notion-gtm-report-v3.md` |
| C3 AI meeting note taker | 7/7 | 是（Fireflies 卖点待再改） | 59.3 | 待补 | 轻微：幻觉/编数字（卖点仍称免费档无限 AI 摘要） | `outputs/ai-meeting-note-taker-gtm-report-v2.md` |
| C4 Raycast | 7/7 | 是（来源待复核） | 61.4 | 待补 | 轻微：来源缺失/非官方（LaunchBar 价格仍未取到；Raycast 自身价数字需复核） | `outputs/raycast-gtm-report-v2.md` |
| C5 CRM for freelancers | 7/7 | 是 | 72.6 | 待补 | 无（年度词已修） | `outputs/crm-for-freelancers-gtm-report-v2.md` |

**第二轮小结**：
- C5 年度词已修；C2 的 Confluence 计费口径已补齐；C4 已把 Raycast 自身定价与官方来源纳入
- 仍未闭合的 3 处：C2 Coda 旧价 vs Superhuman Docs 新价冲突、C3 Fireflies Free 档 AI 摘要限制、C4 LaunchBar 官网 order 页价格抓取（以及 Raycast 自身档位数字自相矛盾）
- 下一步：人工再核 Coda/Superhuman Docs 与 Raycast 官网价；C3 卖点规则若再收紧需在子 Agent 输出模板中强制「档位限定与定价栏一致」，然后第三次重跑 C2–C4；C3–C5 的 token/成本从 LangSmith 补

## 每轮记录模板（复制使用）

```
## 轮次 YYYY-MM-DD

- 模型：`...`
- 本轮改动：（改了哪个 prompt/skill/代码）

| 用例 | 通过项 | 整例通过 | 耗时(s) | Token/成本 | 错误标签 | 输出文件 |
|---|---|---|---|---|---|---|
| C1 | | | | | | |
| C2 | | | | | | |
| C3 | | | | | | |
| C4 | | | | | | |
| C5 | | | | | | |

汇总：整例通过率 _/5；单项通过率 _/35；平均耗时 _s

错误归因：
- 用例：
- 错误标签：
- 根因：
- 改了什么文件：
- 重跑结果：
```
