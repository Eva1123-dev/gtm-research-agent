# Linear GTM 调研报告

**视角假设**：本报告把 Linear 当作「要服务 / 要写 GTM 的产品本身」，竞品则取它主要替代的旧方案（Jira）以及同赛道的对手。要换视角告诉我。以下竞品数据来自联网调研（`market-researcher`，tavily_search 全部调用成功），来源与 `[需核实]` 标注原样保留。

## 板块一：竞品对比表

| 竞品 | 定位 | 核心卖点 | 定价 | 目标用户 | 来源 |
|---|---|---|---|---|---|
| **Jira（Atlassian）** | 通用型项目管理工具，帮「任何团队」plan、track、deliver[来源: https://www.atlassian.com/software/jira/guides/getting-started/introduction] | ① 高度可配置的工作流，适配 Scrum、Kanban 或简单任务跟踪方式；② 跨团队依赖管理与规模化，从单个项目扩展到全组织；③ 生态与集成（数千个 app、marketplace、Rovo AI 自动化） | **有免费档**：Free 永久免费，最多 10 users、2 GB 存储。**最低付费档 Standard $8.48/user/month**（pricing 页展示值，其对应的团队规模与计费周期 [需核实]）；Premium $15.56/user/month；Enterprise 联系销售。**官方 Cloud list pricing 表**：Standard 月付 **$9.05/user/月**（1–100 users），Premium 月付 $18.30；年付时按用户数阶梯，100 users 档下 Standard 为 $9,050/年。**涨价预告**：新价于 2026-10-13 生效，Standard 月付变为 $9.70、Premium 变为 $19.60；官网同时提示 **2026-12-03 起引入 usage-based billing**，实际总成本影响 [需核实]。均按人、按月计费 | 覆盖从单团队到超大型组织（官方称 300,000+ 家公司在用），横跨软件、金融、零售、汽车、政府、生命科学等领域；非工程团队（marketing、IT、ops、design）同样适用。**核心买家是 IT／工程管理者，以及需要合规与治理的中大型组织** | 定价：https://www.atlassian.com/software/jira/pricing ；list pricing 表：https://www.atlassian.com/licensing/future-pricing/cloud/list/pricing-tables ；用户分布：https://www.atlassian.com/software/jira/guides/getting-started/who-uses-jira |
| **Asana** | 「Agentic Work Management」——面向跨部门团队的工作管理平台，连接目标、项目与资源，不限于 issue tracking[来源: https://asana.com/pricing] | ① 跨职能项目与目标对齐（Goals、Portfolios）；② 资源与容量管理（Resource management），让管理者看到谁过载；③ AI 全平台内嵌（AI Teammates、AI Dash、AI Studio credits） | **有免费档**：Personal 永久免费，**仅限 2 users**（任务与项目不限、list/board/calendar 视图、100MB/文件）。**最低付费档 Starter $10.99/user/月（年付）**，月付 $13.49；**Advanced $24.99/user/月（年付）**，月付 $30.49；Enterprise 联系销售。按人、按月计费。（旧 FAQ 页曾写免费档 15 人，与官网当前页冲突，以当前页为准 [需核实]） | 以非工程／跨部门团队为主：Starter 面向小团队与个人，用来追踪项目进度；Advanced 面向成长型团队，需要目标、容量与决策流；Enterprise 面向需要安全治理的大组织。**典型买家是运营、市场、PMO，购买动机是管理审批，而非工程提效** | 定价：https://asana.com/pricing （镜像页 https://asana.com/en/pricing ）；月付价与免费档差异说明：https://asana.com/pricing-legacy.md |
| **Shortcut** | 「Project Management for Teams and Their AI Agents」——面向软件团队的 issue tracking 与项目规划，强调 power and speed without heavy configuration[来源: https://www.shortcut.com] | ① 工程团队的 issue tracking 与 sprint 执行（Stories、Iterations、Backlog、Velocity／cycle time 报表），无需 Jira 式重配置；② 「人 + AI agent 同处一个 workspace 派活」，自研 agent Korey 并支持对接 coding agents；③ 一个平台覆盖产品→设计→领导层（Objectives/OKR、Roadmap、Docs、VCS 自动化） | **有免费档**：Free $0，**最多 10 users、1 个 team**。**最低付费档 Team $8.50/user/月（年付预付）**，月付 $10（Team 支持最多 5 个 teams）；**Business $12/user/月（年付预付）**，月付 $16；Enterprise 自定义报价。按人计费；付费档的 Observer 席位免费 | 面向软件公司内的工程、产品、设计与领导层；免费档 10 人以下，因此覆盖初创到中型软件团队，「Trusted by thousands of software teams」。**与 Linear 高度重叠：同样由工程团队主导、同样面向初创到中型团队** | 定价：https://www.shortcut.com/pricing ；年付／月付差价与免费档：https://www.shortcut.com/faq ；计费口径：https://www.shortcut.com/help/admin/billing-and-plans ；（第三方，营销性质、仅作对比参照）Shortcut 自述对标 Linear：https://www.shortcut.com/blog/8-best-jira-alternatives-for-engineering-teams-in-2026 |

**对照基准：Linear 自身（已核实）**：官网 pricing 共 4 档——Free $0（unlimited members、2 teams、250 issues，含 Agent platform／Automations）、Basic **$10/user/month**、Business **$16/user/month**、Enterprise 自定义报价且**仅年付**（SAML/SCIM、迁移支持）；按 workspace 内活跃用户、按人按月计费，年付／月付基准 [需核实]；Plus 与 Standard 旧套餐正在停用，workspace 将于 2026-02-01 之后的续订日迁移到 Basic／Business／Enterprise。来源：https://linear.app/pricing 、https://linear.app/docs/billing-and-plans 、https://linear.app/docs/changes-to-linears-pricing-plans

## 板块二：GTM 策略建议

- **定位建议**：**「The issue tracker built for speed」——为软件团队而生、开箱即用、零配置负担的 Jira 替代品**。不跟 Jira 拼「任何团队都能用」的广度，也不跟 Asana 拼跨部门管理，而是把论据集中到 Jira 最疼的地方：配置成本、交互速度，以及近期的涨价和用量计费不确定性。官方 `/switch` 页已经明确以 Jira 为替代目标（试点、与 Jira 同步、支持提前解约迁出、对 Jira 年约客户提供费用减免），这条策略有官方动作支撑 [来源: https://linear.app/switch]。
- **定价策略**：**维持 freemium + 按人订阅（按 workspace 内活跃用户计费）**，档位结构保持精简（Free → Basic → Business → Enterprise 四档，不再加中间档）。理由有三点：① Free 档提供 unlimited members，可作为团队内自下而上扩散的入口，因此用 **2 teams 和 250 issues** 这两个限制来拦住只想白用、不愿付费的大组织；② 按人计费与软件团队的预算方式一致，也便于与 Jira（$8.48–$9.05 起）、Shortcut（$8.50 起）在同一张比价表上直接比较；③ Business 档（$16）承载 AI／agent 用量与治理需求，用来争取更高的客单价（ARPU），但**不建议跟进 Jira 的 usage-based billing 方向**——那恰恰是 Linear 现在可以打的「成本可预测」差异点。上述金额与档位均来自官网 pricing 与 docs（见板块一来源），年付折扣幅度未核实，不建议在对外文案里出现具体折扣数字 [需核实]。
- **渠道选择**：
  1. **SEO 对比词与替代词落地页**（`jira alternative`、`linear vs jira`、`linear pricing`）—— 这是唯一能精准接住「已在选型、正在比价」的高意向流量的入口，且与竞品 Shortcut 已在用同一批词（其官网博客直接对标 Linear）形成正面对标。
  2. **开发者社区的第三方评测与工程博客**（工具评测、迁移实录、工程团队技术博客被转述）—— 工程师是这类工具的实际选型人，而且偏向信任同行实测，而非厂商的营销话术。
  3. **Freemium 驱动团队内自下而上扩散 + Jira 迁移专项活动**—— Free 档 unlimited members 让「一个人先用起来」更容易发生；同时用 `/switch` 的试点＋与 Jira 并行同步＋费用减免，把迁移决策的风险门槛降到最低 [来源: https://linear.app/switch]。

> 以上是基于当前公开信息的建议，实际决策需结合产品团队判断；竞品定价变动频繁（Jira 2026-10-13 涨价、2026-12-03 用量计费），上线前建议再核一次官网。

## 板块三：落地页文案初稿

```
标题（H1）：The issue tracker built for speed — purpose-built for software teams.
副标题（H2）：For engineering, product, and design teams at 10–300 person companies who want fast, keyboard-first issue tracking and project planning that works on day one — without Jira's configuration overhead.
卖点 1：**Keyboard-first, fast by default** — Create, prioritize, and close issues without reaching for the mouse; every interaction is designed to feel instant.
卖点 2：**Ready on day one, not after a long setup** — Workflows and views come pre-built for software teams, so you skip the weeks of Jira configuration and admin.
卖点 3：**AI, agents, and automations built in** — Automations and AI are part of the product, not add-ons your team has to wire together itself.
CTA 按钮文案：Start free
```

## 板块四：SEO 选题

1. "jira alternative for engineering teams" — 替代词，用户正在为工程团队找 Jira 的替代方案，属于高意向流量
2. "linear vs jira" — 对比词，用户已在两款工具之间比价，接近决策阶段
3. "best issue tracking tool for software teams" — 选型类泛词，覆盖面最大，用户处在被激发购买需求的最上层阶段
4. "fastest issue tracker for developers" — 把速度当作核心筛选条件，直接对应「速度」这一差异化点
5. "jira is too slow and complicated" — 痛点／挫败型搜索，用户对配置负担不满，转化意愿强
6. "how to migrate from jira to linear" — 迁移类操作词，意图明确、转化率最高
7. "linear pricing per user" — 查价词，用户在做预算评估，商机成本最低
8. "keyboard driven project management tool" — 特性词，用户在找键盘优先的交互体验
9. "issue tracker with built in ai agents" — AI 特性词，承接行业里 agentic 工具的搜索热度
10. "asana vs linear for software teams" — 跨赛道对比词，承接从通用工作管理平台转向工程专用工具的流量

---

*自检：竞品 3 行（不含 Linear 自身对照）、SEO 恰好 10 条且每条为单个英文 query、落地页字段全英文齐全；定价数字均带来源 URL，未核实项已标注 `[需核实]`。*