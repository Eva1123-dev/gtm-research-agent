# Raycast GTM 调研报告

> 视角假设：Raycast 是本报告要服务的目标产品；竞品是它替代的旧方案（macOS Spotlight）以及同一赛道的对手（Alfred、LaunchBar）。若要换成“我们要做一款 Raycast-like 产品”的挑战者视角，告诉我即可。

## 板块一：竞品对比表

| 竞品 | 定位 | 核心卖点 | 定价 | 目标用户 | 来源 |
|------|------|----------|------|----------|------|
| **Alfred**（含 Powerpack） | macOS 效率启动器的经典方案，核心免费、Powerpack 一次性买断 | ① 免费内核即可启动 App、搜索文件和网页，买断制避免重复收费；② Workflows 支持深度自定义，用户可按需搭建自动化任务；③ 付费解锁剪贴板历史、Snippets、文件导航、主题等，能力比系统自带方案强，但不需要订阅 | 核心版**永久免费**；Powerpack **一次性买断、非订阅**：Alfred 6 单用户 £40 / Mega Supporter £70（含终身升级）；旧页面仍显示 Alfred 5 £34 / £59（迁移期新旧价并存）[来源: https://www.alfredapp.com/powerpack , https://www.alfredapp.com/powerpack/buy]；多席位与团队授权价 [需核实] | 在意订阅成本、可接受买断的资深 Mac 用户与进阶用户；愿意自己配置 Workflows，AI 需求弱 | 定价：https://www.alfredapp.com/powerpack （官方）；功能边界：https://www.alfredapp.com/help/why-choose-alfred （官方） |
| **macOS Spotlight**（系统自带方案） | 系统内置的默认搜索入口，用户感知成本为零；macOS Tahoe 26 中升级为可执行操作的统一搜索中心 | ① 无需安装、无需付费，用户无需做采购决定就会使用，因此是所有第三方启动器最大的替代来源；② Tahoe 将文件、文件夹、App、事件、邮件、消息的结果统一排序，并支持按 App、类型、文件夹筛选；③ 内置 Siri AI 与 Apple Intelligence 后，用户可在 Spotlight 中直接对话提问和执行操作，削弱了第三方启动器在“AI 入口”上的差异化 | **完全免费**，内置在 macOS 中，没有订阅和付费档位，也没有买断；Apple 说明部分依赖服务端模型的功能（Siri AI、Shortcuts 云端模型）有每日用量限制，并写明 “Expanded access to such features will be available for a fee in the future” | 全部 Mac 用户（从普通消费者到企业员工）；对普通用户来说已经够用 | https://support.apple.com/en-qa/guide/mac-help/mchlp1008/27/mac/27 （官方）、https://www.apple.com/ca/newsroom/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever （官方） |
| **LaunchBar**（Objective Development） | 以键盘为主的老牌 Mac 数据与 App 启动器，通过输入短缩写访问内容 | ① 极简缩写输入（abbreviation）快速访问 App、文件、联系人、书签、邮件；② 单个许可证可在同一用户的多台 Mac 上使用，价格低于主流订阅方案，适合一次性付费；③ 官方说明“不注册也能用全部功能，只是部分操作偶尔有短暂延迟”，属于低门槛免费试用后买断的模式 | 官方 2014 年发布公告写明单用户许可 **$29（US）**，且未注册也能用（有延迟）[来源: https://obdev.at/de/press/pr/2014-06-11-Objective-Development-Releases-LaunchBar-6.html]；官方 order 页价格由 JS 渲染，本轮未取到当前值，**当前价 [需核实]**；第三方评测（2026）称单机 $29、家庭包 $49 (第三方) [来源: https://makerstack.co/reviews/launchbar-review]；许可类型为 Single（单用户多机/多用户单机）与 Family（同一家庭最多 5 台，非商业）[来源: https://www.obdev.at/launchbar/order.html] | 偏好轻量、键盘驱动、不愿订阅的 Mac 高级用户，通常比较熟悉老牌口碑工具，AI 需求弱 | 官方：https://www.obdev.at/launchbar/order.html 、https://obdev.at/de/press/pr/2014-06-11-Objective-Development-Releases-LaunchBar-6.html |

- Raycast 自身对照基准：Free $0（不含 AI）/ Pro $10 每月（年付 $96，含 500 AI credits/月）/ Pro+ $20 每月 / Max $50 每月；Teams Pro $15/user/月；按人、按月计费，年付约省 20%，**无 lifetime 买断**；Pro 有 7 天试用，Pro+ / Max 无试用 [来源: https://www.raycast.com/pricing , https://manual.raycast.com/billing]
- 两处数据仍需人工复核：LaunchBar 现行挂牌价（官网 JS 渲染取不到数值）；“3,000+ extensions” 为 Raycast 官方口径但子 Agent 未附具体 URL，上线前建议在 raycast.com 复核 [需核实]
- 观察名单：本轮未发现 US/EU 市场具备对等品牌认知的 AI 原生启动器，检索到的多为小型独立/开源替代品，定价与市场地位 [需核实]，暂不入表。

## 板块二：GTM 策略建议

- **定位建议**：Mac 上“最快的那一个键”——免费版就能顶替 Spotlight，付费买的是扩展生态 + AI + 团队共享能力；不和 Alfred 比买断便宜，而比“不用自己搭 Workflows”和“AI 就在同一个命令面板里”。

- **定价策略**：保留 **freemium + 订阅 + AI credits 用量分层** 的三段式。理由：① Spotlight 免费且零切换成本，免费档必须完整覆盖“启动、文件搜索、剪贴板、窗口管理、扩展商店”，否则用户不会开始迁移；② 付费门槛设在 AI credits 上（$10 起、Pro+ / Max 按额度上探），这与 Alfred / LaunchBar 的一次性买断形成差异，也让定价与 AI 推理成本可对齐；③ 团队档按席位 $15/user/月，用“共用 snippets / quicklinks / 扩展”制造协作层面的黏性，这是买断制竞品无法对标的收入曲线；④ 建议评估面向重度 AI 用户的自带模型 key 选项，作为 credits 之外的成本保护方案（当前官方页面未见该模式，需产品侧确认）。以上是基于当前信息的建议，实际决策需结合产品团队判断。

- **渠道选择**：
  1. **SEO 对比页与替代页**（vs Alfred / vs Spotlight / Alfred 免费替代）：决策流量高度集中在对比词与替代词上，而 Alfred 生态已积累大量这类搜索，是最直接的获客切入点。
  2. **开发者社区首发与复访**（Product Hunt、Hacker News、macOS 开发者 newsletter）：目标用户是开发者，这类渠道能在一天内制造集中曝光和口碑扩散，是最容易出现口碑传播的路径之一。
  3. **Mac 效率类创作者内容**（YouTube 效率博主 + 生产力 newsletter，配合优惠码/分佣）：快捷键工作流很难用文案讲清，视频演示的转化效率远高于文字；这条路径有助于直接推动免费版到 Pro 的转化。

## 板块三：落地页文案初稿

```
标题（H1）：Your Mac, One Keystroke Away
副标题（H2）：A keyboard-first command panel that replaces Spotlight — launch apps, search files, manage clipboard history, and run AI without leaving your keyboard.
卖点 1：3,000+ Extensions, One Store — Browse an open extension store built by the community, covering the workflows you need and the ones you haven't thought of yet.
卖点 2：AI In The Same Panel — Raycast AI chats, rewrites text, and connects third-party models, so you never switch apps to get an answer.
卖点 3：Built For Teams — Team plans share snippets, quicklinks, and extensions in the cloud, keeping one command panel consistent across your whole team.
CTA 按钮文案：Download Free for Mac
```

## 板块四：SEO 选题

1. "raycast vs alfred" — 最典型的直接竞品对比，用户已经在两者之间做选择，接近决策阶段
2. "best mac launcher app" — 品类发现词，早期选型人群的入口流量
3. "raycast alternative" — 现有 Raycast 用户在找替换方案，可作为获取竞品用户的切入点
4. "how to replace spotlight on mac" — 指向系统自带方案替换意图，这是 Raycast 最大的替换来源
5. "alfred powerpack alternative" — 不愿买断付费的 Alfred 用户会搜索的替代词，正好对应主力替代词
6. "raycast free vs pro" — 在付费墙前犹豫时的定价疑问，直接影响免费版到付费版的转化
7. "best clipboard manager for mac" — 单点功能词，剪贴板历史是免费档的内置能力，转化路径短
8. "raycast ai credits pricing" — 已在评估 AI 订阅的付费用户，查询额度与成本，是购买阶段的高意向词
9. "keyboard launcher for mac team" — 团队采购场景，指向 Teams 档位，客单价更高
10. "alfred workflows tutorial" — 想自定义自动化的进阶用户；这部分用户通常也会考虑 Raycast extensions，因此值得用内容承接

---

自检备注：已核对——竞品 3 家（不含 Raycast 自身）、SEO 恰好 10 条且全部为英文单条 query、落地页字段齐全且全英文、所有价格数字均带来源或已标 `[需核实]`。