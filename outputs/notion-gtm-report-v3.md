# Notion GTM 调研报告

视角假设：本报告把 Notion 当作**要服务、要写 GTM 的产品本身**。竞品是它在「文档、数据库、项目管理一体化」这个交叉点上最直接的对手，也就是 Coda、ClickUp、Confluence。如果要换视角，告诉我。

### 板块一：竞品对比表

| 竞品 | 定位 | 核心卖点 | 定价 | 目标用户 | 来源 |
|---|---|---|---|---|---|
| **Coda**（母公司已由 Grammarly 更名为 Superhuman，Coda 品牌与定价官方声明不变） | 面向业务运营团队的「文档 + 数据表」一体化工作台，把文档和可以随业务流程变化的业务数据库放在同一页面里 | ① 只有创建者付费，协作者免费：只为 Doc Maker 计费，编辑者与查看者永久免费；② 具备可编程的业务系统能力：connected tables，加上公式、自动化和表单，可替代表格和轻量内部工具；③ 100 多个 Packs 集成，并提供 AI credits 按档位分配 | **有免费档。** Free：共享文档上限 50 个对象、1,000 行表格，自动化 35 次/月（定时）和 100 次/月（事件触发）；非共享个人文档不限。最低付费档 Pro **$10 / Doc Maker / 月**（Editors、Viewers 免费），含 2,000 AI credits/月；Team $30 / Doc Maker / 月；Enterprise 定制。**计费单位是 Doc Maker，而不是全员**。年付折扣口径 `[需核实]` | 业务运营（ops）、财务、市场这类需要「轻量内部工具 + 流程文档」的中小及跨职能团队；协作人数多、写文档的人少的团队成本更低 | [coda.io/pricing](https://coda.io/pricing)；[官方 help：Doc limits](https://help.coda.io/hc/en-us/articles/39555760015757-Overview-Doc-limits)；[品牌更名说明（官方）](https://help.coda.io/hc/en-us/articles/40685056076685-What-s-changing-Grammarly-becomes-Superhuman) |
| **ClickUp** | 面向团队的项目管理、生产力全能平台，把任务、15 种以上视图、Docs、Chat 和 AI 打包进一个工作空间 | ① 免费层宽松：Free Forever 不限成员数；② 项目管理深度超过 Notion：原生时间追踪、Gantt、冲刺报告、Workload 视图，以及每月 5,000 次自动化；③ Docs 与 Chat 内置，ClickUp Brain 在新套餐中已包含 | **有免费档。** Free Forever $0（成员不限，存储仅 60MB）。官网正在把工作区迁移到新套餐，因此**新旧两套价格并存**：旧计划 Unlimited $7/用户/月（年付）、Business $12/用户/月（年付）；新计划 Core **$9/用户/月（年付）**、Business $17（年付）/ $25（月付）、Enterprise 定制。**按人/月计费**，年付显著更便宜。主 pricing 页未直接抓取，建议再核对 `[需核实]` | 从个人与免费小团队（Free、Unlimited）、中型团队（Business）到想替换专业 PM 工具的预算敏感团队 | [help.clickup.com：ClickUp vs Asana 的 features & pricing](https://help.clickup.com/hc/en-us/articles/40976728236951-ClickUp-vs-Asana-Features-pricing-and-use-cases)；[clickup.com/compare](https://clickup.com/compare/monday-vs-clickup)；[clickup.com/blog](https://clickup.com/blog/secure-collaboration-tools) |
| **Confluence**（Atlassian） | 企业级「单一可信来源（source of truth）」知识库与 wiki，核心价值是在 Jira 生态中的组织级知识沉淀 | ① 免费版不限空间与页面数量；② 与 Jira 深度集成，Enterprise 版最多 150 个 space，含 SSO、审计等合规能力；③ AI（Rovo）与白板、自动化按档位进入套餐 | **有免费档。** Free forever：最多 **10 个用户**，2GB 存储，spaces 与 pages 不限，含 3 个活跃白板/用户、每月 50 次自动化步骤。最低付费档 Standard **$5.78/用户/月（年付）**；月付为累进阶梯，1–100 人档 $6.70/用户/月，官网公告 **2026-10-13 起涨至 $7.15/用户/月**。Premium 现价 `[需核实]`；Enterprise 定制。**按人/月计费**，年付约省 17%；官网公告 **2026-12-03 起启用 usage-based billing** | 中大型组织，尤其是已用 Jira 的研发、工程团队与企业 IT 部门，用于内部 wiki、政策文档与知识库 | [atlassian.com/confluence/pricing](https://www.atlassian.com/software/confluence/pricing)；[官方计划说明](https://support.atlassian.com/confluence-cloud/docs/learn-about-confluence-cloud-plans)；[Atlassian 官方阶梯价表](https://www.atlassian.com/licensing/future-pricing/cloud/list/pricing-tables) |

- **Notion 自身定价对照（官网已核）**：Free $0/seat/月；Plus $10/seat/月；Business $20/seat/月；Enterprise 定制（三档均为年付口径，官网标注年付最多省 20%；月付绝对数字本次未抓到，`[需核实]`）。Free 档限制：2 人及以上每个工作区 1,000 个 block、单文件上传 ≤5MB、工作区总存储 512MB、页面历史 7 天 `[需核实：重查官方 pricing 计算]`。Business 档起含 AI credits（每 seat/月 1,500 Standard + 500 Select）与更细粒度数据库权限。来源：[notion.com/pricing](https://www.notion.com/pricing)、[官方 help：block 用量](https://www.notion.com/help/understanding-block-usage)、[官方 help：存储限制](https://www.notion.com/help/file-storage-limits-in-notion)。
- **价格带**：三家最低付费档约 $5.78–$10/人/月，ClickUp 新计划 Core $9 与 Notion Plus 几乎相同，因此「价格」不是 Notion 的差异点，差异必须落在单位价值与免费档门槛上。
- **计费单位是 Notion 的相对弱项**：Coda 按 Doc Maker 计费对「写的人少、看的人多」的组织形成天然价格优势；Notion 按 seat 计费，仅 guest 免费但 guest 看不到 teamspaces。

### 板块二：GTM 策略建议

**定位建议**
Notion 是唯一把文档、数据库、项目管理放进同一个数据模型的团队工作空间：不宣称自己最便宜，而是主打「最少的工具切换，加上最多的内容复用」。这一定位直接对应它的产品结构：同一个 database 可以切换表格、看板、时间线、日历视图，页面之间还可以自由关联。

**定价策略**
继续用 **freemium 加 per-seat 分层订阅**（Free → Plus → Business → Enterprise），并把 **Business 档作为 AI 与治理能力的承接口**，不去跟随按用量计费的潮流。理由：Coda 按 Doc Maker 计费是结构性的价格优势，Notion 正面拼「谁更便宜」赢不了；而 Confluence 已公告 2026-12-03 起启用 usage-based billing，ClickUp 新套餐的 AI 用量也走向额外计费。因此，Notion 可以把「可预测的固定 seat 定价，加上 AI 含在 Business 套餐内」作为可量化的对比优势。
另一个更现实的做法是**调整免费档的门槛，而不是删掉免费档**：Free 的 1,000 block、512MB 存储、5MB 单文件限制是目前最容易让小团队出走的三项因素（Confluence Free 给 10 人且无限页面，ClickUp Free 不限人数）。建议在小团队最常触发的 block 上限上做定向放宽，或提供有时限的 Plus 试用，把「强制升级」改成「主动升级」。这是基于当前信息的建议，实际决策需结合产品团队判断。

**渠道选择**
1. **模板加长尾内容 SEO**：模板库是 Notion 最独特的自然获客入口，围绕模板与具体工作流（公司 wiki、项目看板、OKR）做内容，能覆盖从认知到试用的完整漏斗。
2. **对比与迁移页，以及迁移工具**：竞品正在涨价和换计费模式（Confluence 2026-10-13 涨价、2026-12-03 转 usage-based billing；Coda 并入 Superhuman 套件后 AI 路线图归属变动），因此「迁移」是当下最容易被搜索、转化率也最高的流量场景。
3. **创作者、社区与产品内分享循环**：Notion 的目标用户是知识工作者，YouTube、模板创作者、Reddit、Slack 社群的口碑和「分享出去的页面」本身就是分发，边际成本低于投放；可配套 ambassador 与创作者分成来放大这个循环。
（另建议把 guest 成本纳入 PLG 循环设计：Coda 的 Doc Maker 定价叙事正落在这一软肋上。）

### 板块三：落地页文案初稿

```
标题（H1）：One workspace for your docs, projects, and team knowledge
副标题（H2）：Write docs, build wikis, and track projects in one flexible space that adapts to how your team works.
卖点 1：Replace four tools with one — Docs, databases, project tracking, and your wiki live together, so your team stops switching tabs to get work done.
卖点 2：Connect pages, reuse one database — Link pages to each other and show the same database as a table, board, timeline, or calendar.
卖点 3：Start from a template — Browse a rich template library and get a working workspace in minutes instead of building from scratch.
CTA 按钮文案：Start for free
```

### 板块四：SEO 选题

1. "notion vs confluence" — 对比词，用户在决策前最后一步比较两个平台
2. "notion vs clickup" — 对比词，项目管理场景的高意向流量
3. "notion alternatives" — 替代词，同时承接对免费档限制不满的用户
4. "confluence alternatives for small teams" — 替代词，命中「价格与复杂度」驱动的迁移需求
5. "best all in one workspace app for teams" — 品类词，处于认知期的创业者与团队负责人
6. "best knowledge base software for startups" — 品类词，wiki 与知识库选型
7. "notion free plan limits" — 免费档限制类，用户正卡在上限，接近升级或流失
8. "notion pricing per seat" — 定价类，评估成本的中小团队
9. "how to migrate from confluence to notion" — 迁移类，转化意图最明确
10. "notion templates for project management" — 模板类，量大且直接导向试用

---

自检备注：竞品定价与来源均沿用 `market-researcher` 的联网结果（官网 pricing、help 页），未新增无来源数字；Coda 的年付折扣口径、ClickUp 主 pricing 页、Confluence Premium 现价及 Notion 月付价格保留 `[需核实]`，上线前建议核对一次。