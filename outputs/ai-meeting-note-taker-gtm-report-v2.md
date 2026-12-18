# AI Meeting Note Taker GTM 调研报告

**视角假设**：以下将 "AI meeting note taker" 视为你方要推向海外市场（US、EU）的产品本身，竞品是它所替代的旧方案（人工记笔记、会后手写纪要、手动录入 CRM）及同赛道对手。换视角请告诉我。

---

## 板块一：竞品对比表

| 竞品 | 定位 | 核心卖点 | 定价 | 目标用户 | 来源 |
|---|---|---|---|---|---|
| **Otter.ai** | 从「AI 记事员」升级为「Conversational Knowledge Engine（会话知识引擎）」，自称像拥有自己的执行助理 [来源: https://otter.ai] | ① 关联 Google 或 Microsoft 日历后，AI Agent 自动加入 Zoom、Teams、Meet 并实时转写 + 实时摘要；② 自动抓取会上共享的幻灯片并插入笔记；③ AI Chat 基于团队历史会议知识库回答；④ 打通 Slack、Google Docs、Salesforce、HubSpot、Notion | 有免费档（Basic）；**最低付费档 Pro：月付 $16.99/user/月，年付 $8.33/user/月（$99.99/user/年）**；Business 月付 $30、年付 $19.99/user/月；Enterprise 询价（SSO/SCIM 仅 Enterprise，100 user 起）。按用户/月计费，无按分钟计费，但各档有转写分钟额度；学生、教师 Pro 为 20% off [来源: https://otter.ai/pricing.md] | 个人与 5 人以内小团队（Basic、Pro 上限 5 billed users）；中型团队用 Business（上限 25 billed users）；大企业通过 Enterprise 使用 | https://otter.ai/pricing.md ; https://otter.ai |
| **Fireflies.ai** | 「对话优先的 AI Teammate」，主打跨会议可检索的对话记忆与会后自动化工作流 [来源: https://fireflies.ai/blog/fireflies-vs-grain] | ① 免费档即无限转写 + 无限 AI 摘要；② 跨会议串联信息：Topic Tracker 追踪竞品提及、Task Manager 汇总行动项、AI Skills 自动写回 CRM；③ 多路接入（会议 bot、桌面 App、Chrome 扩展、手机 App、文件上传）+ 100+ 语言；④ 团队级对话智能与管理员分析 | 有免费档（Free forever $0）；**最低付费档 Pro：年付 $10/seat/月，月付 $18/seat/月**；Business 年付 $19、月付 $29 per seat/month；Enterprise $39/seat/月（仅年付）。按席位/月计费、年付最高省 44%，并按档位发放 AI credits（Pro 20、Business 30、Enterprise 50），属用量额度机制而非按分钟计费 [来源: https://fireflies.ai/pricing] [来源: https://guide.fireflies.ai/articles/9606045468-fireflies-billing-terms] | 销售、客户成功、招聘、市场等会议密集团队；个人或小团队从 Pro 起步，成长型公司用 Business，大企业通过 Enterprise 使用 | https://fireflies.ai/pricing ; https://guide.fireflies.ai/articles/9606045468-fireflies-billing-terms |
| **Fathom** | 「#1 rated AI Notetaker / Never Take Notes Again」，强调录音—转写—摘要—行动项全自动，官网明示「AI 不会用你的数据训练」[来源: https://fathom.video] | ① 免费档无限录制 + 无限转写；② 官网自述会后 30 秒出摘要，支持按团队工作流定制摘要模板；③ 纪要与任务自动同步 Slack、Salesforce、HubSpot、Notion、Asana；④ 无 bot 的桌面端录制 + Ask Fathom 全局搜索 + Trackers 关键词、竞品提及监控 | 有免费档（$0，free forever）；**最低付费档两档并存：个人 Premium 月付 $20/user/月、年付 $16；团队 Team 月付 $19/user/月、年付 $15（2 用户起）**；Business 月付 $34、年付 $25 per user/month（2 用户起）。按用户/月计费，官网明确无 credits、无 token、无用量上限；付费档带 90 天 guarantee [来源: https://fathom.video/pricing] | 个人（团队规模 1 人到 1000 人）到企业；重心是销售与客户成功，官网另列市场、运营等跨职能团队 | https://fathom.video/pricing ; https://fathom.video/for/teams |

- 三家免费档设计差异就是付费转化的分水岭：Otter Basic 300 分钟/用户/月、单段上限 30 分钟、仅保留最近 25 条会话；Fireflies Free 无限转写但仅 400 分钟/team 存储；Fathom Free 无限录制转写，但高级摘要模板仅前 5 通电话/月、且不含自动生成行动项 [来源: https://otter.ai/pricing.md] [来源: https://fireflies.ai/pricing] [来源: https://help.fathom.video/en/articles/5290881]
- 三家全部按 seat/user/月 计费，未发现按分钟计价的产品；用量控制体现为额度（Otter 转写分钟、Fireflies AI credits），其中 Fireflies 的 credits 具体消耗规则未逐条核实 [需核实]
- Otter 自家博客出现 Pro $6.67/user/月 的数字，与官方 pricing 页 $8.33 冲突，本表以 pricing 页为准 [需核实]

---

## 板块二：GTM 策略建议

- **定位建议**：不做「什么会都记」的通用记事员，只做销售与客户成功团队的会议记录器。「会议结束前纪要已经写回 CRM，按席位一个价、没有 credits、没有分钟额度」。以 Fireflies、Fathom 的用量额度机制和 Otter 免费档中的 300 分钟额度限制为对比点，把「定价确定性」做成核心差异。
- **定价策略**：Freemium + 单一付费档、按席位订阅（年付为主）。免费档给无限录制与转写（对标 Fathom Free 的慷慨策略，因为转写已是商品化能力），但限制历史留存长度、高级摘要模板数量与 CRM 写回次数，让免费档展示「开会即记录」的价值，同时让「团队协作 + CRM 自动化」成为付费理由。付费档建议控制在年付约 $12–15/seat/月（2 席起），与 Fathom Team 年付 $15 处于同一区间、明显低于 Otter Pro 月付 $16.99，并用「无 credits、无分钟上限」抵消 Otter、Fireflies 更低的年付入门价（$8.33、$10）。*以上价格为基于竞品定价带的建议值，需结合自身转写与 LLM 成本验证 [建议/需核实]。*
- **渠道选择**：
  1. **竞品对比页 + 替代词 SEO**：`otter.ai alternatives`、`fathom vs otter.ai` 这类词的用户已经在做最终权衡，转化路径最短，是三家竞品共同验证过的高意向流量。
  2. **G2、Capterra、Product Hunt 等目录与评测站**：买家正是在这些站点把三家放同一张表比价（本报告的价格信息也多来自这类入口），缺少评分与评论就无法出现在商家的备选名单中。
  3. **Salesforce、HubSpot AppExchange 上架 + 销售与客户成功（CS）社群（LinkedIn 销售社群、RevOps 社群）**：直接触达 AE、CSM 岗位，且与「自动写回 CRM」这一卖点天然一致，上架即可获得自然分发。

*以上为基于当前竞品信息的建议，实际决策需结合你方团队资源与产品形态判断。*

---

## 板块三：落地页文案初稿

```
标题（H1）：Call notes that land in your CRM before your rep closes the tab.

副标题（H2）：The AI meeting note taker built for sales and customer success teams. It joins Zoom, Google Meet and Microsoft Teams without an invite, transcribes from the first minute, and delivers a structured recap with action items — written back into your CRM automatically. One flat price per seat, no credits, no minute caps.

卖点 1：Shows up without an invite
No forwarded links or waiting-room setup: it joins straight from the calendar event, so discovery calls start with the conversation instead of a permissions scramble.

卖点 2：A structured recap with owners, not a transcript dump
Each call ends with a shareable summary and clearly assigned action items, so next steps don't disappear inside a 60-minute transcript nobody reopens.

卖点 3：Flat per-seat pricing — no credits, no minute meters
You pay per seat and nothing else. Tools like Fireflies.ai issue AI credits by plan tier, and Otter.ai's free plan caps you at 300 minutes per user per month with only the last 25 conversations in history — here the seat price is the whole price.

CTA 按钮文案：Book a 20-minute demo
```

备注：文案未出现具体价格数字与免费档额度，因我方定价尚未确定，上线前需按最终 pricing 页补齐 [需核实]。

---

## 板块四：SEO 选题

1. "best ai meeting notetaker" — 最核心的选型词，用户刚开始建立备选名单
2. "otter.ai alternatives" — 替代词，搜这个的人多半刚遇到 Otter 的免费版分钟额度限制
3. "fathom vs otter.ai" — 两家头部竞品的对比词，用户已进入决策阶段
4. "ai notetaker for sales teams" — 岗位场景词，匹配定位与目标受众
5. "ai meeting notes that sync to salesforce" — CRM 自动化需求，直指付费动机
6. "ai note taker without minute limits" — 痛点词，正好对应 Otter 免费版 300 分钟的限制
7. "how to automatically write meeting minutes" — 问题驱动型入口，适合以内容和教程获取流量
8. "fireflies.ai pricing" — 定价调研类，用户在做采购预算比较
9. "granola vs otter.ai" — 邻接竞品（不自动加入会议的本地型工具）的对比词
10. "ai notetaker that works with zoom and google meet" — 平台兼容性查询，安装前流量，容易带来安装