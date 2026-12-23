#!/usr/bin/env python3
"""Append v2.0 Domestic + Common + Iris SVGs and update the v2.0 16:9 cover."""
from pathlib import Path
import xml.etree.ElementTree as ET

OUT_DIR = Path(__file__).resolve().parent.parent / "kbs" / "indie-marketing" / "assets" / "images"
OUT_DIR.mkdir(parents=True, exist_ok=True)

STYLE = """<style>
    text { font-family: "PingFang SC", "Hiragino Sans GB", "Noto Sans SC", "Microsoft YaHei", -apple-system, BlinkMacSystemFont, sans-serif; }
  </style>"""

V2_SVGS = {}

# Updated 00 Cover (16:9 -> 1120x630) for v2.0 4-Part Architecture
V2_SVGS["00-indie-marketing-roadmap.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 630" width="1120" height="630">
  {STYLE}
  <defs>
    <linearGradient id="heroBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="55%" stop-color="#1E293B"/>
      <stop offset="100%" stop-color="#1E1B4B"/>
    </linearGradient>
    <linearGradient id="accentBar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="35%" stop-color="#F43F5E"/>
      <stop offset="70%" stop-color="#34D399"/>
      <stop offset="100%" stop-color="#F59E0B"/>
    </linearGradient>
  </defs>

  <rect width="1120" height="630" fill="url(#heroBg)"/>
  <circle cx="1020" cy="95" r="150" fill="#38BDF8" fill-opacity="0.06"/>
  <circle cx="110" cy="560" r="170" fill="#F43F5E" fill-opacity="0.06"/>
  <rect x="0" y="0" width="1120" height="6" fill="url(#accentBar)"/>

  <rect x="56" y="42" width="420" height="32" rx="16" fill="#1E3A8A" stroke="#38BDF8" stroke-width="1"/>
  <text x="266" y="63" text-anchor="middle" font-size="13.5" font-weight="700" fill="#7DD3FC">INDIE PRODUCT MARKETING v2.0 · 公共底座 × 国内 × 海外</text>

  <text x="56" y="122" font-size="36" font-weight="800" fill="#F8FAFC">独立产品营销实战知识库</text>
  <text x="56" y="156" font-size="15.5" fill="#CBD5E1">绕过 AI 写文案的同质化陷阱：先用 48h 拆透同行流量、赚钱广告与评论区痛点，再按国内与海外两套生态精准获客</text>

  <!-- Pillar 1: Common Base -->
  <rect x="56" y="192" width="236" height="315" rx="16" fill="#FFFFFF" fill-opacity="0.06" stroke="#38BDF8" stroke-width="1.8"/>
  <rect x="74" y="210" width="150" height="26" rx="6" fill="#0284C7"/>
  <text x="149" y="228" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">第一篇 · 公共底座</text>
  <text x="74" y="264" font-size="18" font-weight="700" fill="#F8FAFC">通用情报与转化</text>
  <text x="74" y="292" font-size="12" fill="#94A3B8">国内外通用 · 4 篇核心方法</text>
  <line x1="74" y1="308" x2="274" y2="308" stroke="#334155" stroke-width="1"/>
  <text x="74" y="336" font-size="13" fill="#E2E8F0">• AI 时代真实卡点与先后顺序</text>
  <text x="74" y="366" font-size="13" fill="#E2E8F0">• 前置情报三座大山与反偏差</text>
  <text x="74" y="396" font-size="13" fill="#E2E8F0">• 官网不炫技术与 PMF 红线</text>
  <text x="74" y="426" font-size="13" fill="#E2E8F0">• 一手情报 AI 流与 9h 节奏</text>
  <rect x="74" y="454" width="200" height="34" rx="8" fill="#0C4A6E"/>
  <text x="174" y="476" text-anchor="middle" font-size="12" font-weight="700" fill="#7DD3FC">80% 底层商业与转化逻辑</text>

  <line x1="294" y1="350" x2="316" y2="350" stroke="#38BDF8" stroke-width="2.5"/>
  <polygon points="322,350 313,344 313,356" fill="#38BDF8"/>

  <!-- Pillar 2: China Domestic -->
  <rect x="324" y="192" width="236" height="315" rx="16" fill="#FFFFFF" fill-opacity="0.06" stroke="#FB7185" stroke-width="1.8"/>
  <rect x="342" y="210" width="150" height="26" rx="6" fill="#E11D48"/>
  <text x="417" y="228" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">第二篇 · 国内作战</text>
  <text x="342" y="264" font-size="18" font-weight="700" fill="#F8FAFC">微信 × 小红书全域</text>
  <text x="342" y="292" font-size="12" fill="#94A3B8">中国本土生态 · 6 篇实操</text>
  <line x1="342" y1="308" x2="542" y2="308" stroke="#334155" stroke-width="1"/>
  <text x="342" y="336" font-size="13" fill="#E2E8F0">• 小红书 SEO × 微信双向闭环</text>
  <text x="342" y="366" font-size="13" fill="#E2E8F0">• 搜一搜 · 视频号直播 · 小报童</text>
  <text x="342" y="396" font-size="13" fill="#E2E8F0">• 知乎/微博与豆包元宝 GEO</text>
  <text x="342" y="426" font-size="13" fill="#E2E8F0">• 抖音/B站/即刻与闲鱼测付费</text>
  <rect x="342" y="454" width="200" height="34" rx="8" fill="#881337"/>
  <text x="442" y="476" text-anchor="middle" font-size="12" font-weight="700" fill="#FECDD3">围墙生态 · 私域与合规防封</text>

  <line x1="562" y1="350" x2="584" y2="350" stroke="#34D399" stroke-width="2.5"/>
  <polygon points="590,350 581,344 581,356" fill="#34D399"/>

  <!-- Pillar 3: Global Overseas -->
  <rect x="592" y="192" width="236" height="315" rx="16" fill="#FFFFFF" fill-opacity="0.06" stroke="#34D399" stroke-width="1.8"/>
  <rect x="610" y="210" width="150" height="26" rx="6" fill="#059669"/>
  <text x="685" y="228" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">第三篇 · 海外出海</text>
  <text x="610" y="264" font-size="18" font-weight="700" fill="#F8FAFC">全球社区 · UGC · 造词</text>
  <text x="610" y="292" font-size="12" fill="#94A3B8">Global 生态 · 5 篇实操</text>
  <line x1="610" y1="308" x2="810" y2="308" stroke="#334155" stroke-width="1"/>
  <text x="610" y="336" font-size="13" fill="#E2E8F0">• Similarweb/Meta/Reddit 情报</text>
  <text x="610" y="366" font-size="13" fill="#E2E8F0">• 领英私信/Fiverr 找前 10 用户</text>
  <text x="610" y="396" font-size="13" fill="#E2E8F0">• TikTok Creator Farm 白名单</text>
  <text x="610" y="426" font-size="13" fill="#E2E8F0">• 反向 SEO 造词增长与英文 GEO</text>
  <rect x="610" y="454" width="200" height="34" rx="8" fill="#064E3B"/>
  <text x="710" y="476" text-anchor="middle" font-size="12" font-weight="700" fill="#6EE7B7">开放网页 · 订阅制与放量红线</text>

  <line x1="830" y1="350" x2="852" y2="350" stroke="#F59E0B" stroke-width="2.5"/>
  <polygon points="858,350 849,344 849,356" fill="#F59E0B"/>

  <!-- Pillar 4: Dual Cases & Toolkit -->
  <rect x="860" y="192" width="204" height="315" rx="16" fill="#FFFFFF" fill-opacity="0.06" stroke="#F59E0B" stroke-width="1.8"/>
  <rect x="876" y="210" width="160" height="26" rx="6" fill="#D97706"/>
  <text x="956" y="228" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">第四篇 · 案例与工具箱</text>
  <text x="876" y="264" font-size="18" font-weight="700" fill="#F8FAFC">正反案例与模板</text>
  <text x="876" y="292" font-size="12" fill="#94A3B8">双市场对照 · 6 篇</text>
  <line x1="876" y1="308" x2="1048" y2="308" stroke="#334155" stroke-width="1"/>
  <text x="876" y="336" font-size="13" fill="#E2E8F0">• Higgsfield 造词增长专章</text>
  <text x="876" y="366" font-size="13" fill="#E2E8F0">• AFFiNE × HeyGen/Gamma</text>
  <text x="876" y="396" font-size="13" fill="#E2E8F0">• 国内 4 原型与失败复盘</text>
  <text x="876" y="426" font-size="13" fill="#E2E8F0">• 三栏工具表与 48h 检查单</text>
  <rect x="876" y="454" width="172" height="34" rx="8" fill="#78350F"/>
  <text x="962" y="476" text-anchor="middle" font-size="12" font-weight="700" fill="#FDE68A">已证路径 · 边界 · 缺口</text>

  <rect x="56" y="538" width="1008" height="54" rx="12" fill="#0F172A" stroke="#334155" stroke-width="1.2"/>
  <text x="560" y="570" text-anchor="middle" font-size="14" font-weight="600" fill="#E2E8F0">全库铁律：80% 公共底层通用，20% 国内外本土化定制 ｜ 严守「已证实路径 · 成立边界 · 证据缺口」三分离</text>
</svg>'''

# 02-common-intel-framework.svg (for 01-公共底座/02)
V2_SVGS["02-common-intel-framework.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 450" width="1000" height="450">
  {STYLE}
  <rect width="1000" height="450" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 02：前置情报三座大山与“证据三分离”反偏差护栏</text>

  <!-- 3 Pillars -->
  <rect x="30" y="66" width="295" height="215" rx="14" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
  <rect x="48" y="82" width="185" height="26" rx="6" fill="#2563EB"/>
  <text x="140" y="100" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">大山 1 · 流量盘子在哪</text>
  <text x="48" y="132" font-size="12.5" fill="#1E3A8A">• 锁定 ≤3 个同商业模式竞品</text>
  <text x="48" y="158" font-size="12.5" fill="#1E3A8A">• 拉长 6–12 月辨脉冲 vs 常青</text>
  <text x="48" y="184" font-size="12.5" fill="#1E3A8A">• 扒 Top 引流页与暗流量源头</text>
  <rect x="48" y="218" width="259" height="44" rx="8" fill="#DBEAFE"/>
  <text x="177" y="238" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1E40AF">海外看 Similarweb/Ahrefs</text>
  <text x="177" y="255" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1E40AF">国内看蝉妈妈/千瓜/微信指数/七麦</text>

  <rect x="352" y="66" width="295" height="215" rx="14" fill="#FFFBEB" stroke="#D97706" stroke-width="2"/>
  <rect x="370" y="82" width="185" height="26" rx="6" fill="#D97706"/>
  <text x="462" y="100" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">大山 2 · 投啥广告真赚钱</text>
  <text x="370" y="132" font-size="12.5" fill="#92400E">• 筛连投 ≥30 天与多组复制赢家</text>
  <text x="370" y="158" font-size="12.5" fill="#92400E">• 拆痛点/演示/Offer/落地页 5 维</text>
  <text x="370" y="184" font-size="12.5" fill="#92400E">• 翻爆款广告下方真实评论顾虑</text>
  <rect x="370" y="218" width="259" height="44" rx="8" fill="#FEF3C7"/>
  <text x="499" y="238" text-anchor="middle" font-size="11.5" font-weight="700" fill="#92400E">海外看 Meta/Google/TikTok 广告库</text>
  <text x="499" y="255" text-anchor="middle" font-size="11.5" font-weight="700" fill="#92400E">国内看巨量创意/腾讯广告/聚光赞助</text>

  <rect x="674" y="66" width="296" height="215" rx="14" fill="#ECFDF5" stroke="#059669" stroke-width="2"/>
  <rect x="692" y="82" width="195" height="26" rx="6" fill="#059669"/>
  <text x="789" y="100" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">大山 3 · 用户在评论区骂啥</text>
  <text x="692" y="132" font-size="12.5" fill="#065F46">• 专扒 2–3 星真实付费中差评</text>
  <text x="692" y="158" font-size="12.5" fill="#065F46">• 过“真付费 4 信号”过滤嘴嗨</text>
  <text x="692" y="184" font-size="12.5" fill="#065F46">• VoC 原话直接改成首屏与 Hook</text>
  <rect x="692" y="218" width="260" height="44" rx="8" fill="#D1FAE5"/>
  <text x="822" y="238" text-anchor="middle" font-size="11.5" font-weight="700" fill="#065F46">海外看 Reddit / G2 / App Store</text>
  <text x="822" y="255" text-anchor="middle" font-size="11.5" font-weight="700" fill="#065F46">国内看小红书避雷 / 知乎 / 闲鱼</text>

  <!-- Bottom: Evidence 3-Separation Guardrail -->
  <rect x="30" y="304" width="940" height="122" rx="14" fill="#0F172A"/>
  <text x="55" y="334" font-size="14" font-weight="700" fill="#FDA4AF">拆解铁律：每份情报卡强制做到“证据三分离”（严防视角偏差与幸存者偏差）</text>

  <rect x="55" y="350" width="285" height="58" rx="8" fill="#064E3B" stroke="#34D399" stroke-width="1.2"/>
  <text x="197" y="373" text-anchor="middle" font-size="13" font-weight="700" fill="#6EE7B7">① 已验证路径</text>
  <text x="197" y="395" text-anchor="middle" font-size="11.5" fill="#D1FAE5">有直接页面/数据/一手截图佐证</text>

  <rect x="358" y="350" width="285" height="58" rx="8" fill="#78350F" stroke="#FBBF24" stroke-width="1.2"/>
  <text x="500" y="373" text-anchor="middle" font-size="13" font-weight="700" fill="#FDE68A">② 成立前提与边界</text>
  <text x="500" y="395" text-anchor="middle" font-size="11.5" fill="#FEF3C7">缺哪条前提就不能抄（如 3 秒奇观）</text>

  <rect x="661" y="350" width="285" height="58" rx="8" fill="#881337" stroke="#FB7185" stroke-width="1.2"/>
  <text x="803" y="373" text-anchor="middle" font-size="13" font-weight="700" fill="#FECDD3">③ 证据缺口（拒绝脑补）</text>
  <text x="803" y="395" text-anchor="middle" font-size="11.5" fill="#FFE4E6">未查到 ≠ 没在做，先留白待补证</text>
</svg>'''

# 05-cn-intel-map.svg (Domestic Intel 4-Terminal Map)
V2_SVGS["05-cn-intel-map.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 450" width="1000" height="450">
  {STYLE}
  <rect width="1000" height="450" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 05：国内“超级 App 围墙生态”四端前置情报交叉侦察地图</text>

  <rect x="25" y="66" width="225" height="258" rx="14" fill="#FFF1F2" stroke="#E11D48" stroke-width="2"/>
  <rect x="42" y="82" width="191" height="28" rx="7" fill="#E11D48"/>
  <text x="137" y="101" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">① 小红书种草与搜词</text>
  <text x="42" y="136" font-size="12" font-weight="700" fill="#9F1239">工具：下拉词 · 千瓜 · 灰豚</text>
  <text x="42" y="164" font-size="12" fill="#475569">• 搜“[品类] 避雷 / 平替”</text>
  <text x="42" y="190" font-size="12" fill="#475569">• 看官方号 vs 素人矩阵铺量</text>
  <text x="42" y="216" font-size="12" fill="#475569">• 抓带“赞助”的聚光卡位词</text>
  <text x="42" y="242" font-size="12" fill="#475569">• 扒高赞避雷帖评论区求工具</text>
  <rect x="42" y="274" width="191" height="32" rx="7" fill="#FFE4E6"/>
  <text x="137" y="295" text-anchor="middle" font-size="11.5" font-weight="700" fill="#BE123C">核心：看高意向长尾词与封面</text>

  <rect x="267" y="66" width="225" height="258" rx="14" fill="#ECFDF5" stroke="#059669" stroke-width="2"/>
  <rect x="284" y="82" width="191" height="28" rx="7" fill="#059669"/>
  <text x="379" y="101" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">② 微信生态与卧底私域</text>
  <text x="284" y="136" font-size="12" font-weight="700" fill="#065F46">工具：微信指数 · 腾讯广告库</text>
  <text x="284" y="164" font-size="12" fill="#475569">• 查品牌/痛点词微信指数趋势</text>
  <text x="284" y="190" font-size="12" fill="#475569">• 搜一搜看排前 5 公众号长文</text>
  <text x="284" y="216" font-size="12" fill="#475569">• 腾讯广告库看朋友圈/底栏卡片</text>
  <text x="284" y="242" font-size="12" fill="#475569">• 小号加竞品微信蹲 7 天朋友圈</text>
  <rect x="284" y="274" width="191" height="32" rx="7" fill="#D1FAE5"/>
  <text x="379" y="295" text-anchor="middle" font-size="11.5" font-weight="700" fill="#047857">核心：抄完整私域成交漏斗</text>

  <rect x="509" y="66" width="225" height="258" rx="14" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
  <rect x="526" y="82" width="191" height="28" rx="7" fill="#2563EB"/>
  <text x="621" y="101" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">③ 抖音 / B 站 / 知乎</text>
  <text x="526" y="136" font-size="12" font-weight="700" fill="#1E3A8A">工具：巨量创意 · 蝉妈妈</text>
  <text x="526" y="164" font-size="12" fill="#475569">• 巨量创意看长跑跑量视频脚本</text>
  <text x="526" y="190" font-size="12" fill="#475569">• 看挂载小程序还是引导私域</text>
  <text x="526" y="216" font-size="12" fill="#475569">• B 站搜教程看专业用户追问</text>
  <text x="526" y="242" font-size="12" fill="#475569">• 知乎翻“如何评价/平替”老问题</text>
  <rect x="526" y="274" width="191" height="32" rx="7" fill="#DBEAFE"/>
  <text x="621" y="295" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1D4ED8">核心：拆视觉钩子与理性比价</text>

  <rect x="751" y="66" width="224" height="258" rx="14" fill="#FFFBEB" stroke="#D97706" stroke-width="2"/>
  <rect x="768" y="82" width="190" height="28" rx="7" fill="#D97706"/>
  <text x="863" y="101" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">④ 应用商店 + 闲鱼侦察</text>
  <text x="768" y="136" font-size="12" font-weight="700" fill="#92400E">工具：七麦 · 点点 · 闲鱼搜索</text>
  <text x="768" y="164" font-size="12" fill="#475569">• 七麦看 iOS 榜单与内购年卡价</text>
  <text x="768" y="190" font-size="12" fill="#475569">• 翻近 30 天 1–3 星真实差评</text>
  <text x="768" y="216" font-size="12" fill="#475569">• 闲鱼搜竞品看共享号/代做热度</text>
  <text x="768" y="242" font-size="12" fill="#475569">• 有人卖代做/破解 = 刚需真痛点</text>
  <rect x="768" y="274" width="190" height="32" rx="7" fill="#FEF3C7"/>
  <text x="863" y="295" text-anchor="middle" font-size="11.5" font-weight="700" fill="#B45309">核心：验证真实付费与年卡锚点</text>

  <rect x="45" y="348" width="910" height="74" rx="12" fill="#0F172A"/>
  <text x="500" y="378" text-anchor="middle" font-size="13.5" font-weight="700" fill="#FDE68A">国内本土定价心理提醒：用户警惕免密月订阅自动续费，偏爱 ¥9.9–¥29.9 体验包 / ¥68–¥198 买断年卡</text>
  <text x="500" y="404" text-anchor="middle" font-size="12.5" fill="#CBD5E1">标配微信扫码一键登录 + 微信/支付宝付款；客单过百元时，先加主理人微信看朋友圈活人感再下单极为普遍</text>
</svg>'''

# 06-xhs-wechat-loop.svg (Xiaohongshu <-> WeChat Bidirectional Loop)
V2_SVGS["06-xhs-wechat-loop.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 470" width="1000" height="470">
  {STYLE}
  <rect width="1000" height="470" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 06：小红书 × 微信私域双向增长闭环（种草拉新 · 合规承接 · 反向加热）</text>

  <!-- Left: Xiaohongshu Public Pool -->
  <rect x="30" y="70" width="405" height="305" rx="16" fill="#FFF1F2" stroke="#E11D48" stroke-width="2.2"/>
  <rect x="50" y="88" width="265" height="30" rx="8" fill="#E11D48"/>
  <text x="182" y="108" text-anchor="middle" font-size="13.5" font-weight="700" fill="#FFFFFF">小红书公域（种草与搜索获客池）</text>

  <rect x="50" y="134" width="365" height="68" rx="10" fill="#FFFFFF" stroke="#FDA4AF" stroke-width="1.5"/>
  <text x="66" y="158" font-size="13" font-weight="700" fill="#9F1239">1. 活人实测笔记（拒绝精修硬广）</text>
  <text x="66" y="182" font-size="11.5" fill="#475569">手机拍屏前后对比 · 客观平替横评 · 独立开发迭代日志</text>

  <rect x="50" y="214" width="365" height="68" rx="10" fill="#FFFFFF" stroke="#FDA4AF" stroke-width="1.5"/>
  <text x="66" y="238" font-size="13" font-weight="700" fill="#9F1239">2. 小红书搜索 SEO（吃半年长尾咨询）</text>
  <text x="66" y="262" font-size="11.5" fill="#475569">挖下拉词 → 埋进标题前 12 字 + 正文 + 图片 OCR + 标签</text>

  <rect x="50" y="294" width="365" height="62" rx="10" fill="#FFE4E6"/>
  <text x="66" y="318" font-size="12" font-weight="700" fill="#BE123C">⚠ 严禁正文/私信直发微信号、二维码或“绿泡泡”谐音</text>
  <text x="66" y="340" font-size="11.5" fill="#9F1239">安全路径：企业专业号聚光组件 / 站内粉丝群 / 品牌名搜一搜</text>

  <!-- Center Bidirectional Arrows -->
  <!-- Top Arrow: XHS -> WeChat -->
  <line x1="435" y1="168" x2="555" y2="168" stroke="#059669" stroke-width="3"/>
  <polygon points="565,168 552,160 552,176" fill="#059669"/>
  <rect x="444" y="116" width="112" height="42" rx="8" fill="#ECFDF5" stroke="#10B981" stroke-width="1.5"/>
  <text x="500" y="134" text-anchor="middle" font-size="11.5" font-weight="700" fill="#065F46">合规承接进私域</text>
  <text x="500" y="151" text-anchor="middle" font-size="10.5" fill="#047857">搜品牌名/群/聚光</text>

  <!-- Bottom Arrow: WeChat -> XHS -->
  <line x1="565" y1="286" x2="445" y2="286" stroke="#E11D48" stroke-width="3"/>
  <polygon points="435,286 448,278 448,294" fill="#E11D48"/>
  <rect x="444" y="298" width="112" height="58" rx="8" fill="#FFF1F2" stroke="#F43F5E" stroke-width="1.5"/>
  <text x="500" y="317" text-anchor="middle" font-size="11.5" font-weight="700" fill="#9F1239">微信反推加热</text>
  <text x="500" y="334" text-anchor="middle" font-size="10.5" fill="#BE123C">朋友圈/群真互动</text>
  <text x="500" y="349" text-anchor="middle" font-size="10.5" fill="#BE123C">+ 老用户晒单反哺</text>

  <!-- Right: WeChat Private Pool -->
  <rect x="565" y="70" width="405" height="305" rx="16" fill="#ECFDF5" stroke="#059669" stroke-width="2.2"/>
  <rect x="585" y="88" width="265" height="30" rx="8" fill="#059669"/>
  <text x="717" y="108" text-anchor="middle" font-size="13.5" font-weight="700" fill="#FFFFFF">微信私域（信任转化与复购收钱池）</text>

  <rect x="585" y="134" width="365" height="68" rx="10" fill="#FFFFFF" stroke="#6EE7B7" stroke-width="1.5"/>
  <text x="601" y="158" font-size="13" font-weight="700" fill="#065F46">1. 3 分钟极简激活（企微活码/个人号）</text>
  <text x="601" y="182" font-size="11.5" fill="#475569">通过即发免配置试用链接 + 问 1 句真实场景破冰</text>

  <rect x="585" y="214" width="365" height="68" rx="10" fill="#FFFFFF" stroke="#6EE7B7" stroke-width="1.5"/>
  <text x="601" y="238" font-size="13" font-weight="700" fill="#065F46">2. 朋友圈“活人主理人”日更节奏</text>
  <text x="601" y="262" font-size="11.5" fill="#475569">40% 真实迭代日志 · 30% 用户反馈截图 · 30% 干货解法</text>

  <rect x="585" y="294" width="365" height="62" rx="10" fill="#D1FAE5"/>
  <text x="601" y="318" font-size="12" font-weight="700" fill="#065F46">3. 种子共创群与二次裂变</text>
  <text x="601" y="340" font-size="11.5" fill="#047857">秒级答疑 + 收集付费需求 + 鼓励满意老用户小红书晒单</text>

  <rect x="60" y="396" width="880" height="48" rx="10" fill="#0F172A"/>
  <text x="500" y="425" text-anchor="middle" font-size="13" font-weight="700" fill="#F8FAFC">核心心法：绝不靠互赞群刷量（秒限流）——用微信真实关系链托起小红书初始互动，再把公域搜索流量稳稳接回微信成交</text>
</svg>'''

# 07-wechat-ecosystem.svg (WeChat Full Ecosystem: OA + Search + Channels Live + Xiaobot/Zsxq)
V2_SVGS["07-wechat-ecosystem.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 440" width="1000" height="440">
  {STYLE}
  <rect width="1000" height="440" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 07：微信全域生态四大引擎（搜一搜 · 公众号 · 视频号直播 · 小报童/知识星球）</text>

  <!-- 4 Cards -->
  <rect x="25" y="68" width="225" height="278" rx="14" fill="#ECFDF5" stroke="#059669" stroke-width="2"/>
  <rect x="42" y="84" width="191" height="28" rx="7" fill="#059669"/>
  <text x="137" y="103" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">1. 公众号 + 微信搜一搜</text>
  <text x="42" y="136" font-size="12" font-weight="700" fill="#065F46">国内高意向免费搜索洼地</text>
  <text x="42" y="164" font-size="11.5" fill="#334155">• 标题前段直埋痛点与平替词</text>
  <text x="42" y="188" font-size="11.5" fill="#334155">• 深度长文 + 小绿书高低搭配</text>
  <text x="42" y="212" font-size="11.5" fill="#334155">• 正文中段插小程序卡片秒体验</text>
  <text x="42" y="236" font-size="11.5" fill="#334155">• 同步直通腾讯元宝 AI 检索源</text>
  <rect x="42" y="294" width="191" height="34" rx="8" fill="#D1FAE5"/>
  <text x="137" y="316" text-anchor="middle" font-size="11.5" font-weight="700" fill="#065F46">稳吃长期自然搜索流量</text>

  <rect x="267" y="68" width="225" height="278" rx="14" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
  <rect x="284" y="84" width="191" height="28" rx="7" fill="#2563EB"/>
  <text x="379" y="103" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">2. 视频号 + 录屏答疑直播</text>
  <text x="284" y="136" font-size="12" font-weight="700" fill="#1E3A8A">30+ 职场与老板决策人高密度</text>
  <text x="284" y="164" font-size="11.5" fill="#334155">• 靠朋友点赞/转群撬动社交推流</text>
  <text x="284" y="188" font-size="11.5" fill="#334155">• 每周 1 场 60m 电脑录屏实操播</text>
  <text x="284" y="212" font-size="11.5" fill="#334155">• 现场替观众解决真实文件痛点</text>
  <text x="284" y="236" font-size="11.5" fill="#334155">• 挂小风车/小程序 + 切片复用</text>
  <rect x="284" y="294" width="191" height="34" rx="8" fill="#DBEAFE"/>
  <text x="379" y="316" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1E40AF">极强信任感，适合高客单成交</text>

  <rect x="509" y="68" width="225" height="278" rx="14" fill="#FFFBEB" stroke="#D97706" stroke-width="2"/>
  <rect x="526" y="84" width="191" height="28" rx="7" fill="#D97706"/>
  <text x="621" y="103" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">3. 小报童二级分销杠杆</text>
  <text x="526" y="136" font-size="12" font-weight="700" fill="#92400E">零主体起步 + 30%–60% 返佣</text>
  <text x="526" y="164" font-size="11.5" fill="#334155">• 写 ¥29–¥99 配套实战小册</text>
  <text x="526" y="188" font-size="11.5" fill="#334155">• 把工具权益/会员码打包交付</text>
  <text x="526" y="212" font-size="11.5" fill="#334155">• 激励效率/AI 博主发分销海报</text>
  <text x="526" y="236" font-size="11.5" fill="#334155">• 或给头部专栏读者送独家福利</text>
  <rect x="526" y="294" width="191" height="34" rx="8" fill="#FEF3C7"/>
  <text x="621" y="316" text-anchor="middle" font-size="11.5" font-weight="700" fill="#92400E">借全网博主帮你免费扩量</text>

  <rect x="751" y="68" width="224" height="278" rx="14" fill="#F5F3FF" stroke="#7C3AED" stroke-width="2"/>
  <rect x="768" y="84" width="190" height="28" rx="7" fill="#7C3AED"/>
  <text x="863" y="103" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">4. 知识星球圈层变现</text>
  <text x="768" y="136" font-size="12" font-weight="700" fill="#5B21B6">高净值付费社群与年费复购</text>
  <text x="768" y="164" font-size="11.5" fill="#334155">• 软件 + 情报/模板打包年费会员</text>
  <text x="768" y="188" font-size="11.5" fill="#334155">• 借力头部出海/AI 星球做干货分享</text>
  <text x="768" y="212" font-size="11.5" fill="#334155">• 派发星友专属体验码快速破冰</text>
  <text x="768" y="236" font-size="11.5" fill="#334155">• 沉淀长期续费口碑与案例池</text>
  <rect x="768" y="294" width="190" height="34" rx="8" fill="#EDE9FE"/>
  <text x="863" y="316" text-anchor="middle" font-size="11.5" font-weight="700" fill="#5B21B6">拉高客单价与年度续费率</text>

  <rect x="65" y="368" width="870" height="46" rx="10" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="1.5"/>
  <text x="500" y="396" text-anchor="middle" font-size="12.5" font-weight="700" fill="#991B1B">红线提醒：严禁强制转发朋友圈/3 个群解锁的诱导分享（秒封域名）；承接大流量优先企业微信活码分流</text>
</svg>'''

# 08-cn-zhihu-weibo-geo.svg (Zhihu + Weibo + Chinese AI Search GEO)
V2_SVGS["08-cn-zhihu-weibo-geo.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 450" width="1000" height="450">
  {STYLE}
  <rect width="1000" height="450" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 08：知乎截流、微博借势与中文 AI 搜索（豆包 / 元宝 / DeepSeek / Kimi）GEO 布局</text>

  <!-- Left: 5 Chinese Authoritative Sources -->
  <rect x="25" y="68" width="445" height="300" rx="14" fill="#F8FAFC" stroke="#2563EB" stroke-width="2"/>
  <rect x="45" y="84" width="280" height="28" rx="7" fill="#2563EB"/>
  <text x="185" y="103" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">中文大模型最偏爱的 5 大高权重信源</text>

  <rect x="45" y="124" width="405" height="42" rx="8" fill="#ECFDF5" stroke="#34D399"/>
  <text x="60" y="150" font-size="12" font-weight="700" fill="#065F46">1. 微信公众号深度对比文 → 腾讯元宝原生直连 + DeepSeek/Kimi</text>

  <rect x="45" y="174" width="405" height="42" rx="8" fill="#EFF6FF" stroke="#60A5FA"/>
  <text x="60" y="200" font-size="12" font-weight="700" fill="#1E3A8A">2. 知乎客观横评高赞回答 → 全系大模型 + 百度高权重引用</text>

  <rect x="45" y="224" width="405" height="42" rx="8" fill="#FFF7ED" stroke="#FDBA74"/>
  <text x="60" y="250" font-size="12" font-weight="700" fill="#9A3412">3. 头条号 / 抖音图文同步 → 豆包（字节生态强关联抓取）</text>

  <rect x="45" y="274" width="405" height="42" rx="8" fill="#F5F3FF" stroke="#C4B5FD"/>
  <text x="60" y="300" font-size="12" font-weight="700" fill="#5B21B6">4. 少数派 / 小众软件 / 36氪投稿 → 高信任第三方权威背书</text>

  <rect x="45" y="324" width="405" height="34" rx="8" fill="#F1F5F9" stroke="#94A3B8"/>
  <text x="60" y="346" font-size="12" font-weight="700" fill="#334155">5. GitHub 中文 README + 独立官网结构化 FAQ / 对比表</text>

  <!-- Arrow to AI Engines -->
  <line x1="470" y1="218" x2="522" y2="218" stroke="#4F46E5" stroke-width="3"/>
  <polygon points="532,218 518,210 518,226" fill="#4F46E5"/>
  <text x="498" y="202" text-anchor="middle" font-size="11.5" font-weight="700" fill="#4338CA">联网检索</text>

  <!-- Right Top: Chinese AI Engines -->
  <rect x="534" y="68" width="440" height="145" rx="14" fill="#EEF2FF" stroke="#4F46E5" stroke-width="2"/>
  <rect x="554" y="84" width="265" height="28" rx="7" fill="#4F46E5"/>
  <text x="686" y="103" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">中文 AI 推荐入口（GEO 占位）</text>
  <text x="554" y="138" font-size="13" font-weight="700" fill="#312E81">豆包 · 腾讯元宝 · DeepSeek · Kimi · 通义</text>
  <text x="554" y="164" font-size="12" fill="#4338CA">• 全网统一“品牌名 + 核心品类实体词”</text>
  <text x="554" y="188" font-size="12" fill="#4338CA">• 每月盲测 5 个模型 → 反查底部引用链接逐个补位</text>

  <!-- Right Bottom: Zhihu + Weibo Tactics -->
  <rect x="534" y="228" width="440" height="140" rx="14" fill="#FFFBEB" stroke="#D97706" stroke-width="2"/>
  <rect x="554" y="244" width="265" height="28" rx="7" fill="#D97706"/>
  <text x="686" y="263" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">知乎截流 × 微博实时借势打法</text>
  <text x="554" y="296" font-size="12" fill="#78350F">• 知乎：挑浏览 ≥5万、回答 &lt;80 且老旧的选型题发客观横评</text>
  <text x="554" y="320" font-size="12" fill="#78350F">• 微博：实时盯竞品涨价/宕机/吐槽窗口发救急平替方案</text>
  <text x="554" y="344" font-size="12" fill="#78350F">• 给 5万–50万粉工具/数码博主投 15 秒动图 + 免费体验码</text>

  <rect x="65" y="388" width="870" height="40" rx="10" fill="#0F172A"/>
  <text x="500" y="413" text-anchor="middle" font-size="12.5" font-weight="700" fill="#F8FAFC">核心原则：知乎客观对比 3–5 个工具（坦诚写局限）+ 官网结构化对比表 ＝ 同时吃下自然搜索与中文 AI 推荐</text>
</svg>'''

# 11-iris-0-to-1-cases.svg (AFFiNE Anti-Pattern vs HeyGen/Gamma + PMF Thresholds)
V2_SVGS["11-iris-0-to-1-cases.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 490" width="1000" height="490">
  {STYLE}
  <rect width="1000" height="490" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 11：流量 ≠ 赚钱——AFFiNE 反面教训、HeyGen/Gamma 0→1 与 PMF 红线（生姜 Iris 复盘）</text>

  <!-- Card 1: AFFiNE Anti-pattern -->
  <rect x="25" y="64" width="305" height="252" rx="14" fill="#FFF1F2" stroke="#E11D48" stroke-width="2"/>
  <rect x="43" y="80" width="269" height="28" rx="7" fill="#E11D48"/>
  <text x="177" y="99" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">✗ 反面教材：AFFiNE（8 万+ Star）</text>
  <text x="43" y="132" font-size="12.5" font-weight="700" fill="#9F1239">融资千万美金 → 仅赚几十万美金</text>
  <text x="43" y="158" font-size="12" fill="#475569">• 定位发散：To B/C/大客户全想做</text>
  <text x="43" y="182" font-size="12" fill="#475569">• 官网炫底层框架（BlockSuite）无场景</text>
  <text x="43" y="206" font-size="12" fill="#475569">• 狂抄 30 分钟高级功能，10 分钟人已走</text>
  <rect x="43" y="236" width="269" height="62" rx="8" fill="#FFE4E6"/>
  <text x="177" y="260" text-anchor="middle" font-size="12" font-weight="700" fill="#9F1239">对照：NocoBase 仅 2–3 万 Star</text>
  <text x="177" y="282" text-anchor="middle" font-size="12" font-weight="700" fill="#BE123C">商业化跑通 → 年赚 1,000–2,000 万元</text>

  <!-- Card 2: HeyGen -->
  <rect x="348" y="64" width="304" height="252" rx="14" fill="#ECFDF5" stroke="#059669" stroke-width="2"/>
  <rect x="366" y="80" width="268" height="28" rx="7" fill="#059669"/>
  <text x="500" y="99" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">✓ 正面标杆 1：HeyGen（ARR 1 亿$）</text>
  <text x="366" y="132" font-size="12.5" font-weight="700" fill="#065F46">先验真付费 → 死磕单场景 → 极速转化</text>
  <text x="366" y="158" font-size="12" fill="#334155">• 先去“全球版闲鱼”Fiverr 开店接单</text>
  <text x="366" y="182" font-size="12" fill="#334155">• $30 对标 $100 月接 30 单验出真刚需</text>
  <text x="366" y="206" font-size="12" fill="#334155">• 半年 1,800 场访谈（创始人亲做 973 场）</text>
  <rect x="366" y="236" width="268" height="62" rx="8" fill="#D1FAE5"/>
  <text x="500" y="260" text-anchor="middle" font-size="12" font-weight="700" fill="#065F46">把“注册 → Aha → 付款”压进 3 分钟</text>
  <text x="500" y="282" text-anchor="middle" font-size="11.5" fill="#047857">死磕“数字人出镜口播”单一场景</text>

  <!-- Card 3: Gamma -->
  <rect x="670" y="64" width="305" height="252" rx="14" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
  <rect x="688" y="80" width="269" height="28" rx="7" fill="#2563EB"/>
  <text x="822" y="99" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">✓ 正面标杆 2：Gamma（敢踩刹车）</text>
  <text x="688" y="132" font-size="12.5" font-weight="700" fill="#1E3A8A">PH 周注册飙到 3,000 → 98% 当场流失</text>
  <text x="688" y="158" font-size="12" fill="#334155">• 发现编辑超 10 分钟激活率不到 10%</text>
  <text x="688" y="182" font-size="12" fill="#334155">• 果断停掉一切增长动作整整 3 个月</text>
  <text x="688" y="206" font-size="12" fill="#334155">• 半年上千场访谈 + All-in AI 重改激活</text>
  <rect x="688" y="236" width="269" height="62" rx="8" fill="#DBEAFE"/>
  <text x="822" y="260" text-anchor="middle" font-size="12" font-weight="700" fill="#1E40AF">2023 初迎来真正爆发式增长</text>
  <text x="822" y="282" text-anchor="middle" font-size="11.5" fill="#1D4ED8">注册数是虚的，留存与付费才是真的</text>

  <!-- Bottom: PMF Conversion Thresholds & Scaling Guardrails -->
  <rect x="25" y="338" width="950" height="130" rx="14" fill="#0F172A"/>
  <text x="50" y="368" font-size="14" font-weight="700" fill="#38BDF8">出海 0→1 必守两条硬刻度：注册转付费 PMF 红线 &amp; 放量资金门槛</text>

  <rect x="50" y="384" width="160" height="66" rx="8" fill="#1E293B" stroke="#34D399" stroke-width="1.3"/>
  <text x="130" y="408" text-anchor="middle" font-size="12" fill="#94A3B8">2C 普通消费</text>
  <text x="130" y="434" text-anchor="middle" font-size="16" font-weight="800" fill="#34D399">&gt; 1.5%</text>

  <rect x="225" y="384" width="160" height="66" rx="8" fill="#1E293B" stroke="#38BDF8" stroke-width="1.3"/>
  <text x="305" y="408" text-anchor="middle" font-size="12" fill="#94A3B8">2ProC 专业个人</text>
  <text x="305" y="434" text-anchor="middle" font-size="16" font-weight="800" fill="#38BDF8">5% – 8%</text>

  <rect x="400" y="384" width="160" height="66" rx="8" fill="#1E293B" stroke="#F59E0B" stroke-width="1.3"/>
  <text x="480" y="408" text-anchor="middle" font-size="12" fill="#94A3B8">2SMB 中小企业</text>
  <text x="480" y="434" text-anchor="middle" font-size="16" font-weight="800" fill="#FBBF24">10% – 15%</text>

  <rect x="580" y="384" width="372" height="66" rx="8" fill="#1E293B" stroke="#FB7185" stroke-width="1.3"/>
  <text x="600" y="408" font-size="12" font-weight="700" fill="#FECDD3">放量节制纪律：</text>
  <text x="600" y="428" font-size="11.5" fill="#E2E8F0">• ARR &lt; $50万前不上重广告、绝不找代投（月烧 $1万）</text>
  <text x="600" y="444" font-size="11.5" fill="#E2E8F0">• 实打实赚到 $100万现金前不开海外办公室</text>
</svg>'''

for fn, svg in V2_SVGS.items():
    ET.fromstring(svg)
    p = OUT_DIR / fn
    p.write_text(svg, encoding="utf-8")
    print(f"Generated {fn:38s} ({len(svg):5d} bytes)")
print("All v2.0 SVGs generated!")
