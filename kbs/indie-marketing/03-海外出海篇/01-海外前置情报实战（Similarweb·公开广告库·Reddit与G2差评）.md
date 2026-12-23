# 03-01 · 海外前置情报实战（Similarweb · 公开广告库 · Reddit/G2 差评）

> 相比国内围墙花园，海外市场的巨大优势是**网页生态高度开放、广告库公开透明、社区匿名差评极度直白**。花 48 小时把这套海外三件套跑完，你就能看透 80% 同行的底牌。

![竞品流量 5 步拆解流水线与破解 Direct 暗流量](../assets/images/02-competitor-traffic-pipeline.svg)

---

## 一、海外看站与流量还原：看穿同行真盘子

> **💡 一句话大白话**：对海外还没概念时，先去 **Product Hunt 年榜/分类榜、Hacker News (Show HN)、GitHub Trending** 挑出 **≤ 3 个商业模式一致**的竞品，再用下面五步拆透它们的流量底牌。

### 1. 五步看站 SOP（30 分钟拆完一个竞品）
1. **定盘子与趋势**：装 **Similarweb 免费浏览器插件** 看月均访问量、近 3–6 个月涨跌曲线、国家分布（别只盯美国，东南亚越南/马来西亚、欧洲小语种常有洼地）以及渠道饼图；顺手去 **Wayback Machine (`web.archive.org`)** 翻它 1 年前和半年前的首页，看它做过什么转型、砍了哪些废功能。
2. **扒全站结构**：直接访问 `https://竞品域名/sitemap.xml`，配合 Google 搜 `site:竞品域名/tools`、`/vs`、`/alternatives`、`/motion`，瞬间摸清对方是靠首页、免费工具、对比页还是玩法页吃流量。
3. **辨清 SEO vs 社媒驱动**：用 **Ahrefs Free Traffic Checker / Semrush** 看自然搜索词里**非品牌词 vs 品牌词**比例——非品牌泛词多是 SEO 驱动；80%+ 全是品牌名且曲线呈脉冲锯齿，多半是短视频/社媒/大 V 种草。
4. **顺藤摸瓜抄渠道通讯录**：导出竞品的外链（Referring Domains）和引荐流量，筛出 DR 20–75 的导航站、`"Best X Tools"` 盘点文博主、YouTube 评测与带 `?via=` / `?ref=` 的联盟推广源。
5. **移动端 App 补充拆解**：用 **Sensor Tower / AppMagic / FoxData** 看月下载与收入估算，直接看 App Store 底部“App 内购买项目”价格阶梯，并结合近 30 天新增评论密度验真假热度。

### 2. 破解爆款 AI 站“60% Direct 暗流量”黑箱
- **短视频暗流**：去 TikTok / YouTube Shorts / Reels 搜品牌名，看是否有海量几万–百万播视频引发观众手动搜网址；
- **X / Discord / Newsletter 暗流**：去 X 搜品牌名与域名，去 Google 搜 `"competitor.com" substack OR newsletter`；
- **老用户书签复购**：结合 Similarweb 单次停留时长（>4–8 分钟且平滑稳定 = 高留存好生意）。

### 3. 持续静默监控
用 **Changedetection.io / Visualping** 监控 3–5 个核心竞品的首页、Pricing 页与 Changelog；用测试邮箱走完对方“注册不激活 → 免费用完 → 取消订阅”全套自动化邮件漏斗。

---

## 二、海外公开广告库透视：只抄真在赚钱的长跑赢家

![竞品广告透视漏斗与小预算最小测试结构](../assets/images/03-ad-spy-funnel.svg)

| 平台 | 免费官方入口与实操要点 | 怎么筛出“真在赚钱的现金牛素材”？ |
| --- | --- | --- |
| **Meta (FB / IG)** | [Meta Ad Library](https://www.facebook.com/ads/library/)（地区选 All、类别选 All Ads；搜不到就进对方 IG 主页 → `About → Active Ads`）。很多 B2B 工具也在投 Meta 做再营销和痛点测试 | **两大铁证**：① 连续投放 **≥ 30–90 天未关**；② 同一个角度被微调成 **5–20 组变体**同时在跑 |
| **Google / YouTube** | [Google Ads Transparency Center](https://adstransparency.google.com/) 输域名查在投文字搜索广告与 YouTube 视频，配合 Semrush/SpyFu 看 Paid Keywords | 拆对手花高价 CPC 买的**30 字符核心卖点承诺**，并追踪它把流量导去了哪个专属对比/体验落地页 |
| **TikTok** | [TikTok Creative Center → Top Ads](https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/en) 按国家与 Conversions 筛选 | 看高转化视频的 **CTR 曲线与掉帧点**，拆前 3 秒视觉反差画面与第一句口播台词 |
| **Reddit** | Reddit 无完善官方广告库 → 建 1 个纯净侦察号只加入 10–15 个目标买家 Subreddit，主动搜 10 篇竞品帖触发画像，连续 3 天刷 Feed 截图 `Promoted` 贴 | 重点拆**敢把评论区打开、且下方有真实正向讨论**的原生口吻 Reddit 广告 |

- **拆广告绝不只抄文案，必拆 5 维转化链**：① 人群与触发痛点 ② 前 3 秒演示动作 ③ 信任背书 ④ 低门槛 Offer 钩子 ⑤ 跳转落地页一致性——**再把热门广告帖下方的评论区翻个底朝天**，直接拿走买家的最后顾虑。

---

## 三、Reddit、G2 与应用商店差评挖掘（VoC 淘金）

![Reddit 与差评区一手需求挖掘及 VoC 转化闭环](../assets/images/04-voc-mining-loop.svg)

1. **找高纯度买家 Subreddit（避开只有同行的 `r/SaaS` 和 `r/SideProject`）**：
   - 在 Google 搜 `site:reddit.com "竞品名"`，看竞品用户到底扎堆在哪几个 `r/xxx`；按职业身份与工作流找 5k–150k 成员的中小垂直版块；用 `anvaka.github.io/sayit` 拓展关联子版块。
2. **5 组直接复制即用的 Google `site:reddit.com` 黄金语法**（勾选工具 → 过去 1 年）：
   ```text
   site:reddit.com ("alternative to [竞品]" OR "switching from [竞品]" OR "leaving [竞品]")
   site:reddit.com "[赛道词]" ("frustrated with" OR "hate using" OR "drives me crazy")
   site:reddit.com "[赛道词]" ("willing to pay" OR "happy to pay" OR "is there a tool")
   site:reddit.com/r/[子版块] ("best tool for" OR "recommend" OR "vs")
   site:reddit.com "[竞品]" ("too expensive" OR "price hike" OR "overpriced")
   ```
3. **1–3 星差评集中采集**：B2B 看 **G2（重点看 `What do you dislike?`）** / Capterra / Trustpilot；App 看 **App Store / Google Play**；插件看 **Chrome Web Store**；视频看 **YouTube 测评评论区带问号（`?`）的高赞追问**。
4. **低成本自动监控流**：Reddit 子版块原生支持 `.rss`（或用免费 **F5Bot**），接轻量 LLM 每日过滤掉 `I built / launching` 同行自推水帖，只把 8 分以上真抱怨推给你。
