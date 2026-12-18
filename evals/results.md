# 验收记录

## 最终交付结果（2026-12-18 第二轮重跑后）

- 模型：`deepseek:deepseek-v4-flash`
- 服务：本地 `langgraph dev`（`--n-jobs-per-worker 4`），Supervisor + `market-researcher`（Tavily 同步）+ `content-writer`（异步）
- 验收人：本人
- 最终报告（`outputs/`）：`linear-gtm-report.md`（C1）、`notion-gtm-report-v3.md`（C2）、`ai-meeting-note-taker-gtm-report-v2.md`（C3）、`raycast-gtm-report-v2.md`（C4）、`crm-for-freelancers-gtm-report-v2.md`（C5）

### 结果总表

| 用例 | 通过项 | 整例通过 | 耗时(s) | Token/成本 | 错误标签 | 最终输出文件 |
|---|---|---|---|---|---|---|
| C1 Linear | 7/7 | 是 | 58.0 | 140.7K / $0.01212（Supervisor 139.5K + content_writer 1.234K） | 无 | `outputs/linear-gtm-report.md` |
| C2 Notion | 7/7 | 是（Coda 待复核） | 58.8 | 207.5K（成本待补） | 轻微：过时信息/来源冲突 | `outputs/notion-gtm-report-v3.md` |
| C3 AI meeting note taker | 7/7 | 是（Fireflies 卖点待再改） | 59.3 | 210K（成本待补） | 轻微：幻觉/编数字 | `outputs/ai-meeting-note-taker-gtm-report-v2.md` |
| C4 Raycast | 7/7 | 是（来源待复核） | 61.4 | 198K（成本待补） | 轻微：来源缺失/非官方 | `outputs/raycast-gtm-report-v2.md` |
| C5 CRM for freelancers | 7/7 | 是 | 72.6 | 215K（成本待补） | 无 | `outputs/crm-for-freelancers-gtm-report-v2.md` |

**汇总**：整例通过率 **5 / 5**（形式检查 35 / 35 项全过）；平均耗时 **62.0 s**（58.0 + 58.8 + 59.3 + 61.4 + 72.6 = 310.1 / 5）；Token 合计约 **971.2K**（C1 成本 $0.01212，C2–C5 成本待从 LangSmith 补）。

> 说明：5/5 是 7 项形式检查的通过率；人工抽查另外发现 3 处遗留轻微问题（见“已知限制”），均不影响形式通过，但不建议把对应结论当作最终事实引用。

---

## 逐项明细

### C1 · Linear → `outputs/linear-gtm-report.md`

- 1 首行 H1 + 无客套话：通过（`# Linear GTM 调研报告`）
- 2 竞品表 3 行 + 列齐全 + 官网来源：通过（Jira / Asana / Shortcut，官网 pricing 页）
- 3 定价有来源或 `[需核实]`：通过
- 4 GTM 三要素一致：通过
- 5 落地页全英文 5 字段：通过
- 6 SEO 10 条单 query：通过
- 7 无中英混排 / 无多余大段落：通过（有简短视角假设、对照基准段与末尾自检行）
- 人工抽查（Jira / Asana 官网 pricing 页）：基础定价、套餐结构、主要卖点与官网吻合度较高（一致）
- 备注：Asana 作为 Linear 直接竞品略牵强（跨职能工作管理 vs issue tracking）；报告对两家"AI 代理工作操作系统"叙事（Jira Agent-ready plans、Asana Work Graph + AI Teammates）捕捉不足，属可补强的调研维度

### C2 · Notion → `outputs/notion-gtm-report-v3.md`

- 1 首行 H1 + 无客套话：通过（`# Notion GTM 调研报告`）
- 2 竞品表 3 行 + 列齐全 + 官网来源：通过（Coda / Confluence / ClickUp；第三方来源已标 `(第三方)`）
- 3 定价有来源或 `[需核实]`：通过
- 4 GTM 三要素一致：通过
- 5 落地页全英文 5 字段：通过
- 6 SEO 10 条单 query：通过
- 7 无中英混排 / 无多余大段落：通过（仅余 3 条短 bullet + 表后一句计费口径提示，略长但符合"2–3 条短 bullet"规则）
- 人工抽查与第二轮修正：
  - Confluence：v3 已写清年付 $5.78 / 月付 $6.70（1–100 用户）及 2026 调价/转 usage billing ✅
  - ClickUp / Notion 基准：与官网一致 ✅
  - **Coda：已注明母公司更名为 Superhuman，但仍引用旧价 $10/$30 并称"官方声明不变"，与抽查到的 Superhuman Docs $12 / $33（年付）冲突 ⚠️ → 待人工复核（known limitation）**
- 历史问题已闭环：第一版（v1）因板块一后多出「竞争格局速读」5 条大段评论未过第 7 项；已在 `skills/content-review/SKILL.md` 补检查项并重跑通过

### C3 · AI meeting note taker → `outputs/ai-meeting-note-taker-gtm-report-v2.md`

- 1 首行 H1 + 无客套话：通过（`# AI Meeting Note Taker GTM 调研报告`）
- 2 竞品表 3 行 + 列齐全 + 官网来源：通过（Otter.ai / Fireflies.ai / Fathom，官网 pricing 页）
- 3 定价有来源或 `[需核实]`：通过
- 4 GTM 三要素一致：通过（定位「不露脸的 unlimited notetaker」）
- 5 落地页全英文 5 字段：通过
- 6 SEO 10 条单 query：通过
- 7 无中英混排 / 无多余大段落：通过（板块一后 2 条带来源短 bullet，略长）
- 人工抽查：Otter / Fathom 与官网一致 ✅；**Fireflies 卖点仍写「免费档即无限转写 + 无限 AI 摘要」，与上一轮官网抽查的 Free 档 Limited AI summaries 冲突，定价栏也未标限制 ⚠️ → 待再收紧（known limitation）**

### C4 · Raycast → `outputs/raycast-gtm-report-v2.md`

- 1 首行 H1 + 无客套话：通过（`# Raycast GTM 调研报告`）
- 2 竞品表 3 行 + 列齐全 + 官网来源：通过（Alfred / Apple Spotlight / LaunchBar）
- 3 定价有来源或 `[需核实]`：通过
- 4 GTM 三要素一致：通过
- 5 落地页全英文 5 字段：通过
- 6 SEO 10 条单 query：通过
- 7 无中英混排 / 无多余大段落：通过（板块一后 3 条短 bullet，略长）
- 人工抽查与第二轮修正：
  - Alfred / Apple Spotlight：与官网一致 ✅；Alfred 团队授权（Corporate Licensing）可补
  - **LaunchBar：v2 已引官方 order/press 页并标第三方，但仍称 order 页 JS 渲染取不到当前价，€35/€59 仍标 `[需核实]` ⚠️**
  - **Raycast 自身定价：v2 已写入并附官网来源，但 "Pro $10/月（年付 $96）" 自相矛盾（$96/年 ≈ $8/月），且档位数字与上一轮官网抽查（Pro+ $16/月、Teams Pro+ $20）不一致 ⚠️ → 待人工复核（known limitation）**

### C5 · CRM for freelancers → `outputs/crm-for-freelancers-gtm-report-v2.md`

- 1 首行 H1 + 无客套话：通过（`# CRM for freelancers GTM 调研报告`）
- 2 竞品表 3 行 + 列齐全 + 官网来源：通过（HoneyBook / Bonsai / Dubsado，官网 pricing 页）
- 3 定价有来源或 `[需核实]`：通过（收费/费率未抓到的项已标 `[需核实]`）
- 4 GTM 三要素一致：通过
- 5 落地页全英文 5 字段：通过
- 6 SEO 10 条单 query：通过（第二轮已把 "best crm for freelancers 2025" 改为 "best crm for freelancers"，无过期年份 ✅）
- 7 无中英混排 / 无多余大段落：通过（板块一后 1 条简短定价注意 blockquote）
- 人工抽查：HoneyBook / Bonsai / Dubsado 官网定价、套餐与卖点一致 ✅
- 备注：Bonsai「7 天试用」「合同法律审核」在官网 pricing 页未见，未证伪

---

## 已知限制（遗留问题）

1. **C2 Coda 定价口径**：报告的 $10/$30 来自仍显示旧价的 `coda.io/pricing`，未按抽查到的 Superhuman Docs $12/$33 双口径标注，需人工复核
2. **C3 Fireflies 卖点限定**：卖点栏把 AI 摘要写成免费档无限，与官网 Free 档 Limited 冲突；根因是文案概括未与定价栏交叉校验，需进一步在子 Agent 输出模板中强制
3. **C4 官网价格抓取**：LaunchBar order 页价格仍 `[需核实]`；Raycast 自身档位数字与上一轮抽查不一致且内部换算矛盾，需人工复核
4. **成本数据**：C2–C5 的 token 已记录但美元成本待从 LangSmith 补
5. **测试范围**：仅人工端到端验收（5 条用例 × 7 项），无自动化单元/集成测试，属作品集项目的已知边界

---

## 错误归因与改进记录

| 日期 | 现象 | 错误标签 | 根因 | 改了什么 | 重跑结果 |
|---|---|---|---|---|---|
| 2026-12-17 | content-writer 任务长期 pending，板块三写成"生成失败" | 超时/失败 | `langgraph dev` 单 worker 只能并发 1 个 run | server 启动加 `--n-jobs-per-worker 4` | 通过（并行运行、约 5s 完成） |
| 2026-12-17 | 落地页文案称 Triage/Code Intelligence 免费档已含 | 幻觉/编数字 | content-writer 缺事实约束，主 Agent 未核对 | 增加 `skills/content-review` 质检清单并接入 Supervisor 工作流 | 通过（自检已修正为 Business 档功能） |
| 2026-12-18 | C2 Notion 板块一后多出「竞争格局速读」5 条大段评论 | 格式违规 | 根 AGENTS.md 仅写"不要加其他模板外的大段落"，未在 content-review 清单里单列 | `skills/content-review/SKILL.md` 格式检查新增：板块一竞品表后不得插入模板外大段分析（确需保留压成 2–3 条短 bullet 或删去） | 通过（重跑已删去该段，7/7） |
| 2026-12-18 | C2 抽查发现 Coda 定价过时（现 Superhuman Docs $12/$33 年付）、Confluence 未注计费口径 | 过时信息/来源冲突 | 引用了仍显示旧价的 `coda.io/pricing`；第三方月付口径未说明档位 | 调研 AGENTS/SKILL 补「品牌更名或新旧价并存以新品牌官网为准并双口径标注」「计费周期+档位区间写全」；content-review 补对应检查项 | 部分通过（v3：Confluence 已补齐；Coda 仍冲突，待人工复核） |
| 2026-12-18 | C3 抽查发现 Fireflies 卖点称「所有档位（含免费）无限 AI 纪要」，与官网 Free 档 Limited AI summaries 冲突 | 幻觉/编数字 | 卖点概括把付费档特性泛化到免费档，质检未与定价栏交叉核对 | content-review 一致性补「卖点里的档位限定必须与定价栏及来源一致，不能把付费档特性写成免费档」 | 未完全修复（v2 卖点仍写「免费档即无限转写 + 无限 AI 摘要」，待再收紧） |
| 2026-12-18 | C4 抽查发现 LaunchBar €35/€59 官网 order 页可直接读到，报告称「官方未抓到价格」并引用第三方 | 来源缺失/非官方 | 抓取官网 order 页失败后未换路径重试，直接降级第三方 | 调研 AGENTS/SKILL 补「官网价格页抓取失败时换路径（pricing.md / help / order / checkout）重试并保留官方链接」 | 部分通过（v2 已引官方页并标第三方；当前价仍 `[需核实]`） |
| 2026-12-18 | C4 报告称「Raycast 自身定价未在本轮核实」，但官网 pricing 页可直接读到 | 来源缺失/非官方 | 只把竞品当调研对象，主体产品自身定价未抓官网就标 `[需核实]` | 调研 AGENTS/SKILL 补「主体产品自身定价也要从官网 pricing 核一遍并写入补充说明」 | 已改但待复核（v2 已写入并附官网来源；数字自相矛盾/与抽查不一致，待人工复核） |
| 2026-12-18 | C5 SEO 第 2 条写 "best crm for freelancers 2025"，当前已是 2026-12 | SEO不合格 | 模型沿用训练数据年份，未按当前日期生成年度词 | 根 AGENTS.md SEO 规则与 content-review 补「年度词只能用当前年份或省略年份」 | 通过（v2 已改为 "best crm for freelancers"） |

---

## 过程记录

- **第一轮（2026-12-18）**：C1–C5 首跑，C2 v1 格式违规 → 补 content-review 格式检查项并重跑通过；抽查发现 5 类轻微问题进入归因表
- **第二轮（2026-12-18 晚）**：落实 4 条 prompt 修正（`subagents/market-researcher/AGENTS.md`、`analyze-market/SKILL.md`、`skills/content-review/SKILL.md`、根 `AGENTS.md`）后重跑 C2–C5，交付最终 5 份报告；C5 年度词修复、C2 Confluence 口径修复、C4 补入 Raycast 自身定价，剩 3 处遗留列入“已知限制”
- 第一轮旧版本报告已清理，仅保留最终版 5 份

---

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
