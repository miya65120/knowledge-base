#!/usr/bin/env python3
"""Generate cohesive popular-science header illustrations for kbs/longmen-overseas."""

from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent.parent / "kbs" / "longmen-overseas"
SVG_DIR = ROOT / "assets" / "svg"
IMG_DIR = ROOT / "assets" / "images"

FONT = "PingFang SC, Hiragino Sans GB, RODE Noto Sans CJK SC R, sans-serif"
MONO = "SF Mono, Menlo, Monaco, monospace"

SHARED_DEFS = """
  <defs>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#E2E8F0" stroke-width="0.8" opacity="0.65"/>
      <circle cx="0" cy="0" r="1.2" fill="#CBD5E1" opacity="0.8"/>
    </pattern>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FAF8F5"/>
      <stop offset="55%" stop-color="#F6F9FC"/>
      <stop offset="100%" stop-color="#EEF5F3"/>
    </linearGradient>
    <linearGradient id="tealGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#14B8A6"/>
      <stop offset="100%" stop-color="#0F766E"/>
    </linearGradient>
    <linearGradient id="orangeGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FB923C"/>
      <stop offset="100%" stop-color="#EA580C"/>
    </linearGradient>
    <linearGradient id="indigoGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#6366F1"/>
      <stop offset="100%" stop-color="#4338CA"/>
    </linearGradient>
    <linearGradient id="amberGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FBBF24"/>
      <stop offset="100%" stop-color="#D97706"/>
    </linearGradient>
    <radialGradient id="glowTeal" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#14B8A6" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="#14B8A6" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowOrange" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#F97316" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#F97316" stop-opacity="0"/>
    </radialGradient>
    <filter id="cardShadow" x="-10%" y="-10%" width="120%" height="125%">
      <feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#0F172A" flood-opacity="0.08"/>
    </filter>
    <filter id="softShadow" x="-10%" y="-10%" width="120%" height="125%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#0F172A" flood-opacity="0.06"/>
    </filter>
    <marker id="arrowTeal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0D9488"/>
    </marker>
    <marker id="arrowNavy" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
    </marker>
    <marker id="arrowOrange" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#EA580C"/>
    </marker>
  </defs>
"""


def wrap_svg(tag: str, title: str, subtitle: str, body: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900">
{SHARED_DEFS}
  <rect width="1600" height="900" fill="url(#bgGrad)"/>
  <rect width="1600" height="900" fill="url(#grid)"/>

  <circle cx="1340" cy="170" r="340" fill="url(#glowTeal)"/>
  <circle cx="230" cy="740" r="320" fill="url(#glowOrange)"/>

  <rect x="48" y="40" width="1504" height="820" rx="28" fill="none" stroke="#CBD5E1" stroke-width="1.5" opacity="0.7"/>
  <rect x="84" y="76" width="144" height="36" rx="18" fill="#0F172A"/>
  <text x="156" y="100" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="600" fill="#F8FAFC" letter-spacing="1">{tag}</text>

  <text x="246" y="103" font-family="{FONT}" font-size="33" font-weight="700" fill="#0F172A">{title}</text>
  <text x="84" y="144" font-family="{FONT}" font-size="19" font-weight="400" fill="#475569">{subtitle}</text>

  <line x1="84" y1="168" x2="1516" y2="168" stroke="#E2E8F0" stroke-width="1.5"/>

{body}

  <text x="84" y="832" font-family="{FONT}" font-size="15" fill="#64748B">龙门客栈 S01E05 · 出海实战知识库（不晚篇）</text>
  <text x="1516" y="832" text-anchor="end" font-family="{MONO}" font-size="14" fill="#94A3B8">OLD KEYWORDS · REAL DEMAND · LONG-TERM COMPOUNDING</text>
</svg>
"""


def svg_00_roadmap() -> str:
    body = """
  <!-- 4-step curved journey -->
  <path d="M 225 460 C 390 460, 410 310, 560 310 C 710 310, 730 460, 880 460 C 1030 460, 1050 300, 1210 300 C 1320 300, 1360 250, 1415 225"
        fill="none" stroke="#0D9488" stroke-width="5" stroke-dasharray="12 8" marker-end="url(#arrowTeal)"/>

  <!-- Card 1 -->
  <g transform="translate(96, 330)" filter="url(#cardShadow)">
    <rect width="278" height="285" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <rect width="278" height="10" rx="5" fill="url(#orangeGrad)"/>
    <circle cx="139" cy="84" r="42" fill="#FFF7ED" stroke="#FDBA74" stroke-width="2"/>
    <!-- Compass icon -->
    <circle cx="139" cy="84" r="22" fill="none" stroke="#EA580C" stroke-width="3.5"/>
    <polygon points="139,67 146,84 139,101 132,84" fill="#EA580C"/>
    <rect x="89" y="140" width="100" height="24" rx="12" fill="#FFEDD5"/>
    <text x="139" y="157" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#C2410C">STEP 01</text>
    <text x="139" y="194" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">看站与选词</text>
    <text x="139" y="222" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#475569">5 轮竞品拆解 SOP</text>
    <text x="139" y="246" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#475569">11 种找词与词根体系</text>
    <text x="139" y="270" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="700" fill="#EA580C">不造势，只借势验证</text>
  </g>

  <!-- Card 2 -->
  <g transform="translate(426, 200)" filter="url(#cardShadow)">
    <rect width="278" height="285" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <rect width="278" height="10" rx="5" fill="url(#amberGrad)"/>
    <circle cx="139" cy="84" r="42" fill="#FEFCE8" stroke="#FDE047" stroke-width="2"/>
    <!-- Link chain icon -->
    <rect x="115" y="75" width="24" height="16" rx="8" fill="none" stroke="#D97706" stroke-width="3.5"/>
    <rect x="139" y="75" width="24" height="16" rx="8" fill="none" stroke="#D97706" stroke-width="3.5"/>
    <rect x="89" y="140" width="100" height="24" rx="12" fill="#FEF3C7"/>
    <text x="139" y="157" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#B45309">STEP 02</text>
    <text x="139" y="194" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">稀缺外链与冷启</text>
    <text x="139" y="222" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#475569">跳出 AI 导航站内卷</text>
    <text x="139" y="246" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#475569">8 种低成本冷启动法</text>
    <text x="139" y="270" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="700" fill="#D97706">90 天拿到第一批订单</text>
  </g>

  <!-- Card 3 -->
  <g transform="translate(756, 330)" filter="url(#cardShadow)">
    <rect width="278" height="285" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <rect width="278" height="10" rx="5" fill="url(#tealGrad)"/>
    <circle cx="139" cy="84" r="42" fill="#F0FDFA" stroke="#5EEAD4" stroke-width="2"/>
    <!-- Funnel icon -->
    <polygon points="116,66 162,66 146,88 146,104 132,104 132,88" fill="#0D9488"/>
    <rect x="89" y="140" width="100" height="24" rx="12" fill="#CCFBF1"/>
    <text x="139" y="157" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#0F766E">STEP 03</text>
    <text x="139" y="194" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">漏斗与定价实验</text>
    <text x="139" y="222" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#475569">11 个核心转化埋点</text>
    <text x="139" y="246" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#475569">积分包 vs 订阅 A/B 测</text>
    <text x="139" y="270" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="700" fill="#0D9488">算清单位经济毛利账</text>
  </g>

  <!-- Card 4 -->
  <g transform="translate(1086, 200)" filter="url(#cardShadow)">
    <rect width="278" height="285" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <rect width="278" height="10" rx="5" fill="url(#indigoGrad)"/>
    <circle cx="139" cy="84" r="42" fill="#EEF2FF" stroke="#A5B4FC" stroke-width="2"/>
    <!-- Grid / Fleet icon -->
    <rect x="119" y="65" width="17" height="17" rx="4" fill="#4F46E5"/>
    <rect x="142" y="65" width="17" height="17" rx="4" fill="#818CF8"/>
    <rect x="119" y="88" width="17" height="17" rx="4" fill="#818CF8"/>
    <rect x="142" y="88" width="17" height="17" rx="4" fill="#4F46E5"/>
    <rect x="89" y="140" width="100" height="24" rx="12" fill="#E0E7FF"/>
    <text x="139" y="157" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#4338CA">STEP 04</text>
    <text x="139" y="194" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">站群与长期复利</text>
    <text x="139" y="222" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#475569">主力/引流/实验站分级</text>
    <text x="139" y="246" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#475569">内页/外链自动化提效</text>
    <text x="139" y="270" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="700" fill="#4F46E5">3–4 个核心站稳定创收</text>
  </g>

  <!-- Global plane / globe badge top right -->
  <g transform="translate(1430, 210)">
    <circle cx="0" cy="0" r="34" fill="#0F172A"/>
    <circle cx="0" cy="0" r="22" fill="none" stroke="#5EEAD4" stroke-width="2"/>
    <ellipse cx="0" cy="0" rx="10" ry="22" fill="none" stroke="#5EEAD4" stroke-width="1.8"/>
    <line x1="-22" y1="0" x2="22" y2="0" stroke="#5EEAD4" stroke-width="1.8"/>
  </g>

  <!-- Bottom dual-track summary -->
  <g transform="translate(96, 668)" filter="url(#softShadow)">
    <rect width="1408" height="114" rx="18" fill="#0F172A"/>
    <text x="34" y="40" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#5EEAD4">全库核心结论：从日入万刀新词 → 回归老词长期经营，先按阶段选对打法</text>
    <rect x="34" y="56" width="654" height="40" rx="10" fill="#1E293B" stroke="#334155"/>
    <text x="361" y="81" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#F8FAFC">还没出首单的新手：先用「新词/小闭环」赚到 $100~$1000 正反馈活下来</text>
    <rect x="716" y="56" width="658" height="40" rx="10" fill="#0D9488"/>
    <text x="1045" y="81" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14.5" font-weight="700" fill="#FFFFFF">跑通闭环的开发者：用「老词 + 稀缺外链 + 漏斗优化」沉淀多年现金流资产</text>
  </g>
"""
    return wrap_svg(
        "出海知识库总览",
        "龙门客栈 S01E05：从 0 到长期经营的出海网站实战地图",
        "前美团产品经理「不晚」4 小时复盘：覆盖选词、看站、外链、冷启、转化与 88 问",
        body,
    )


def svg_01_new_vs_old() -> str:
    body = """
  <!-- Left Card: New Keyword Pulse vs Old Keyword Compound -->
  <g transform="translate(84, 200)" filter="url(#cardShadow)">
    <rect width="700" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">波形对比：新词脉冲 vs 老词复利</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">区别不在关键词年龄，而在于「事件驱动热度」还是「反复出现的真实任务」</text>

    <!-- Chart area -->
    <g transform="translate(46, 110)">
      <rect width="608" height="230" rx="16" fill="#F8FAFC" stroke="#E2E8F0"/>
      <!-- Axes -->
      <line x1="48" y1="192" x2="574" y2="192" stroke="#94A3B8" stroke-width="1.5"/>
      <line x1="48" y1="28" x2="48" y2="192" stroke="#94A3B8" stroke-width="1.5"/>
      <!-- Pulse curve (New Keyword) -->
      <path d="M 55 186 Q 90 184, 118 48 Q 145 170, 210 184 L 560 186" fill="none" stroke="#F97316" stroke-width="4"/>
      <circle cx="118" cy="54" r="6" fill="#EA580C"/>
      <text x="134" y="54" font-family="PingFang SC, sans-serif" font-size="14" font-weight="700" fill="#C2410C">新词：单日破万刀，窗口短、竞争快涌入</text>
      <!-- Compound curve (Old Keyword) -->
      <path d="M 55 188 C 170 185, 230 165, 310 128 C 390 92, 465 72, 565 56" fill="none" stroke="#0D9488" stroke-width="4.5"/>
      <circle cx="565" cy="56" r="6" fill="#0D9488"/>
      <text x="315" y="156" font-family="PingFang SC, sans-serif" font-size="14" font-weight="700" fill="#0F766E">老词：3~6 个月起量，持续积累长期收入</text>
    </g>

    <!-- Comparison cards -->
    <g transform="translate(46, 362)">
      <rect x="0" y="0" width="294" height="190" rx="16" fill="#FFF7ED" stroke="#FDBA74"/>
      <text x="20" y="34" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#C2410C">新词打法（拼速度与时机）</text>
      <text x="20" y="66" font-family="PingFang SC, sans-serif" font-size="14" fill="#7C2D12">• 来源：新模型发布、热点玩法</text>
      <text x="20" y="94" font-family="PingFang SC, sans-serif" font-size="14" fill="#7C2D12">• 投入：开发速度、广告投流抢窗口</text>
      <text x="20" y="122" font-family="PingFang SC, sans-serif" font-size="14" fill="#7C2D12">• 风险：热度衰减快、情绪易焦虑</text>
      <text x="20" y="156" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="700" fill="#EA580C">适合：需先拿 $100~$1000 正反馈</text>

      <rect x="314" y="0" width="294" height="190" rx="16" fill="#F0FDFA" stroke="#5EEAD4"/>
      <text x="334" y="34" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#0F766E">老词打法（拼体验与耐心）</text>
      <text x="334" y="66" font-family="PingFang SC, sans-serif" font-size="14" fill="#134E4A">• 来源：修图/转格式等反复任务</text>
      <text x="334" y="94" font-family="PingFang SC, sans-serif" font-size="14" fill="#134E4A">• 投入：产品打磨、内页、外链维护</text>
      <text x="334" y="122" font-family="PingFang SC, sans-serif" font-size="14" fill="#134E4A">• 关键：依然要每周发外链改产品</text>
      <text x="334" y="156" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="700" fill="#0D9488">适合：跑通闭环后追求多年现金流</text>
    </g>
  </g>

  <!-- Right Card: Business Assessment & Unit Economics -->
  <g transform="translate(816, 200)" filter="url(#cardShadow)">
    <rect width="700" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">先算生意账：选赛道的 4 个前置检验</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">先从生意而不是关键词出发：能不能交付、划不划算、是否轻运营？</text>

    <g transform="translate(36, 102)">
      <rect x="0" y="0" width="304" height="114" rx="14" fill="#F8FAFC" stroke="#CBD5E1"/>
      <text x="20" y="32" font-family="PingFang SC, sans-serif" font-size="16.5" font-weight="700" fill="#0F172A">1. 利润与市场天花板</text>
      <text x="20" y="60" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#475569">单用户价值太低或市场过小，</text>
      <text x="20" y="84" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#475569">即使有流量也未必覆盖成本</text>

      <rect x="324" y="0" width="304" height="114" rx="14" fill="#F8FAFC" stroke="#CBD5E1"/>
      <text x="344" y="32" font-family="PingFang SC, sans-serif" font-size="16.5" font-weight="700" fill="#0F172A">2. 运营轻重与人手</text>
      <text x="344" y="60" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#475569">独立开发者慎碰重客服/重销售/</text>
      <text x="344" y="84" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#475569">依赖线下资源的重运营生意</text>

      <rect x="0" y="130" width="304" height="114" rx="14" fill="#F8FAFC" stroke="#CBD5E1"/>
      <text x="20" y="162" font-family="PingFang SC, sans-serif" font-size="16.5" font-weight="700" fill="#0F172A">3. 核心胜负手与交付能力</text>
      <text x="20" y="190" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#475569">自己能否稳定判断生成质量？</text>
      <text x="20" y="214" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#475569">（如不懂电商提示词便不硬做）</text>

      <rect x="324" y="130" width="304" height="114" rx="14" fill="#F8FAFC" stroke="#CBD5E1"/>
      <text x="344" y="162" font-family="PingFang SC, sans-serif" font-size="16.5" font-weight="700" fill="#0F172A">4. 低价逻辑与平台风险</text>
      <text x="344" y="190" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#475569">同行凭什么敢卖低价？是否有</text>
      <text x="344" y="214" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#475569">上游成本优势或平台政策风险？</text>
    </g>

    <!-- Unit economics sample -->
    <rect x="36" y="368" width="628" height="186" rx="16" fill="#0F172A"/>
    <text x="60" y="404" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#5EEAD4">单位经济拆账示例（10,000 月访客 · 1% 转化 · 客单 $19）</text>
    <g transform="translate(60, 424)">
      <rect x="0" y="0" width="132" height="62" rx="10" fill="#1E293B"/>
      <text x="66" y="26" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#94A3B8">总收入</text>
      <text x="66" y="50" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#F8FAFC">$1,900</text>

      <text x="148" y="38" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" fill="#94A3B8">−</text>
      <rect x="164" y="0" width="142" height="62" rx="10" fill="#1E293B"/>
      <text x="235" y="26" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#94A3B8">付费/免费API</text>
      <text x="235" y="50" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#FCA5A5">$800</text>

      <text x="322" y="38" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" fill="#94A3B8">−</text>
      <rect x="338" y="0" width="132" height="62" rx="10" fill="#1E293B"/>
      <text x="404" y="26" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#94A3B8">退款/投流/服务器</text>
      <text x="404" y="50" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#FCA5A5">$650</text>

      <text x="486" y="38" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" fill="#94A3B8">=</text>
      <rect x="502" y="0" width="80" height="62" rx="10" fill="#0D9488"/>
      <text x="542" y="26" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#CCFBF1">毛余</text>
      <text x="542" y="50" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#FFFFFF">$450</text>
    </g>
    <text x="60" y="532" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#CBD5E1">关键提醒：免费用户消耗、失败重试与退款会吃掉大量毛利，不能只看 API 单价</text>
  </g>
"""
    return wrap_svg(
        "认知与赛道",
        "新词 vs 老词：如何在现金流、性格与长期复利之间做选择",
        "不是谁更高级，而是两种完全不同的生意模型与个人生活节奏匹配",
        body,
    )


def svg_02_competitor() -> str:
    body = """
  <!-- Top: Step 1 Channel Diagnosis -->
  <g transform="translate(84, 198)" filter="url(#cardShadow)">
    <rect width="1432" height="190" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="44" font-family="PingFang SC, sans-serif" font-size="21" font-weight="700" fill="#0F172A">看站第一原则：先用 Similarweb / AITDK 确定获客引擎，再决定研究什么</text>
    <text x="36" y="72" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#64748B">如果对手靠 TikTok 爆款视频起量而你只会 SEO，就算把外链全部抄走也无法复刻结果</text>

    <g transform="translate(36, 92)">
      <rect x="0" y="0" width="322" height="76" rx="14" fill="#F0FDFA" stroke="#5EEAD4"/>
      <text x="20" y="30" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#0F766E">1. 自然搜索（SEO）驱动</text>
      <text x="20" y="56" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#134E4A">查外链锚文本 · 起量内页 · 站长其他站</text>

      <rect x="345" y="0" width="322" height="76" rx="14" fill="#FFF7ED" stroke="#FDBA74"/>
      <text x="365" y="30" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#C2410C">2. 社媒内容（TikTok/YT）驱动</text>
      <text x="365" y="56" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#7C2D12">抽 20 条内容样本 · 爆款与非爆款对照</text>

      <rect x="690" y="0" width="322" height="76" rx="14" fill="#EEF2FF" stroke="#A5B4FC"/>
      <text x="710" y="30" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#4338CA">3. AI 搜索（GEO）驱动</text>
      <text x="710" y="56" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#312E81">查 ChatGPT 引用来源与开头两段文本结构</text>

      <rect x="1035" y="0" width="325" height="76" rx="14" fill="#FFFBEB" stroke="#FCD34D"/>
      <text x="1055" y="30" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#B45309">4. 付费广告（SEM/信息流）</text>
      <text x="1055" y="56" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#78350F">重点拆着陆页转化率、套餐锚定与客单价</text>
    </g>
  </g>

  <!-- Bottom: 5-Round Competitor Dissection SOP -->
  <g transform="translate(84, 414)" filter="url(#cardShadow)">
    <rect width="1432" height="370" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="46" font-family="PingFang SC, sans-serif" font-size="21" font-weight="700" fill="#0F172A">五轮竞品深度拆解 SOP：从表面流量还原到可执行的行动项</text>
    <text x="36" y="74" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#64748B">很多站长连自己的站都没完整用过，更别说像真实付费用户那样走一遍竞品</text>

    <g transform="translate(36, 98)">
      <rect x="0" y="0" width="256" height="236" rx="16" fill="#F8FAFC" stroke="#CBD5E1"/>
      <rect x="18" y="18" width="84" height="26" rx="8" fill="#0F172A"/>
      <text x="60" y="36" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="12.5" font-weight="700" fill="#F8FAFC">Round 1</text>
      <text x="18" y="72" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#0F172A">快速初筛</text>
      <text x="18" y="96" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#0D9488">10~15 分钟</text>
      <text x="18" y="128" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#334155">• 记录域名与品类</text>
      <text x="18" y="154" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#334155">• 目标国家与语种</text>
      <text x="18" y="180" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#334155">• 主渠道与收费模式</text>
      <text x="18" y="206" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#334155">• 判断是否值得深挖</text>

      <rect x="276" y="0" width="256" height="236" rx="16" fill="#F8FAFC" stroke="#CBD5E1"/>
      <rect x="294" y="18" width="84" height="26" rx="8" fill="#0D9488"/>
      <text x="336" y="36" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="12.5" font-weight="700" fill="#FFFFFF">Round 2</text>
      <text x="294" y="72" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#0F172A">拆词与外链</text>
      <text x="294" y="96" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#0D9488">30~60 分钟</text>
      <text x="294" y="128" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#334155">• 区分品牌词/需求词</text>
      <text x="294" y="154" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#334155">• 追问内页为何起量</text>
      <text x="294" y="180" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#334155">• 首页 vs 内页外链节奏</text>
      <text x="294" y="206" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#334155">• 顺藤摸瓜看站长他站</text>

      <rect x="552" y="0" width="256" height="236" rx="16" fill="#F8FAFC" stroke="#CBD5E1"/>
      <rect x="570" y="18" width="84" height="26" rx="8" fill="#EA580C"/>
      <text x="612" y="36" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="12.5" font-weight="700" fill="#FFFFFF">Round 3</text>
      <text x="570" y="72" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#0F172A">真实用户走通</text>
      <text x="570" y="96" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#EA580C">桌面 + 手机端实测</text>
      <text x="570" y="128" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#334155">• 免登录能否立即用</text>
      <text x="570" y="154" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#334155">• 免费额度与生成效果</text>
      <text x="570" y="180" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#334155">• 默认选中哪档套餐</text>
      <text x="570" y="206" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#334155">• 差评/移动端卡点</text>

      <rect x="828" y="0" width="256" height="236" rx="16" fill="#F8FAFC" stroke="#CBD5E1"/>
      <rect x="846" y="18" width="84" height="26" rx="8" fill="#4F46E5"/>
      <text x="888" y="36" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="12.5" font-weight="700" fill="#FFFFFF">Round 4</text>
      <text x="846" y="72" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#0F172A">还原起量前夜</text>
      <text x="846" y="96" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#4F46E5">Wayback + 时间筛选</text>
      <text x="846" y="128" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#334155">• 找流量第一个拐点</text>
      <text x="846" y="154" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#334155">• 回看前 30~90 天变化</text>
      <text x="846" y="180" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#334155">• 定期快照 sitemap</text>
      <text x="846" y="206" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#334155">• 对比初版与现版差异</text>

      <rect x="1104" y="0" width="256" height="236" rx="16" fill="#F0FDFA" stroke="#5EEAD4" stroke-width="2"/>
      <rect x="1122" y="18" width="84" height="26" rx="8" fill="#0F766E"/>
      <text x="1164" y="36" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="12.5" font-weight="700" fill="#FFFFFF">Round 5</text>
      <text x="1122" y="72" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#0F766E">输出 3 条验证动作</text>
      <text x="1122" y="96" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#0D9488">1~2 月定期回访</text>
      <text x="1122" y="128" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#134E4A">• 哪个场景词有机会？</text>
      <text x="1122" y="154" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#134E4A">• 哪项体验能做得更好？</text>
      <text x="1122" y="180" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#134E4A">• 哪个渠道小成本先测？</text>
      <text x="1122" y="206" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="700" fill="#0F766E">记录进看站表闭环</text>
    </g>
  </g>
"""
    return wrap_svg(
        "竞品分析",
        "深度看站指南：不只是扒外链，而是还原一个人如何赚钱",
        "从流量渠道判断到 5 轮拆解 SOP，将「眼红他人流量」变成可验证的产品判断",
        body,
    )


def svg_03_keywords_backlinks() -> str:
    body = """
  <!-- Left: 5-Layer Keyword Root Expansion + 11 Methods -->
  <g transform="translate(84, 200)" filter="url(#cardShadow)">
    <rect width="750" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">11 种找词方法核心：5 层词根拆分树（示例：照片修复）</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">核心不是机械生成 1000 个词，而是看清每个词对应的「人 × 任务 × 意图」</text>

    <g transform="translate(36, 102)">
      <rect x="0" y="0" width="678" height="54" rx="12" fill="#0F172A"/>
      <text x="24" y="33" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#5EEAD4">L1 核心需求</text>
      <text x="155" y="33" font-family="PingFang SC, sans-serif" font-size="15" fill="#F8FAFC">photo restoration · restore old photos · old photo repair</text>

      <rect x="0" y="66" width="678" height="54" rx="12" fill="#F0FDFA" stroke="#5EEAD4"/>
      <text x="24" y="99" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#0F766E">L2 替换对象</text>
      <text x="155" y="99" font-family="PingFang SC, sans-serif" font-size="15" fill="#134E4A">family photos · black &amp; white · damaged · scanned photos</text>

      <rect x="0" y="132" width="678" height="54" rx="12" fill="#EFF6FF" stroke="#93C5FD"/>
      <text x="24" y="165" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#1D4ED8">L3 具体动作</text>
      <text x="155" y="165" font-family="PingFang SC, sans-serif" font-size="15" fill="#1E3A8A">repair scratches · remove stains · colorize · unblur</text>

      <rect x="0" y="198" width="678" height="54" rx="12" fill="#FFFBEB" stroke="#FCD34D"/>
      <text x="24" y="231" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#B45309">L4 使用场景</text>
      <text x="155" y="231" font-family="PingFang SC, sans-serif" font-size="15" fill="#78350F">family archive · genealogy · old wedding photos</text>

      <rect x="0" y="264" width="678" height="54" rx="12" fill="#FFF7ED" stroke="#FDBA74"/>
      <text x="24" y="297" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#C2410C">L5 约束修饰</text>
      <text x="155" y="297" font-family="PingFang SC, sans-serif" font-size="15" fill="#7C2D12">online · free · without signup · batch · high resolution</text>
    </g>

    <!-- Other key radar sources -->
    <g transform="translate(36, 444)">
      <text x="0" y="20" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#0F172A">更多高潜找词雷达（找别人还没盯上的词）</text>
      <rect x="0" y="34" width="214" height="76" rx="12" fill="#F8FAFC" stroke="#CBD5E1"/>
      <text x="16" y="62" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#0D9488">榜单与托管域</text>
      <text x="16" y="88" font-family="PingFang SC, sans-serif" font-size="13" fill="#475569">Toolify / HF / pages.dev</text>

      <rect x="232" y="34" width="214" height="76" rx="12" fill="#F8FAFC" stroke="#CBD5E1"/>
      <text x="248" y="62" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#EA580C">社媒早期溢出</text>
      <text x="248" y="88" font-family="PingFang SC, sans-serif" font-size="13" fill="#475569">TikTok / X / Reddit 先火</text>

      <rect x="464" y="34" width="214" height="76" rx="12" fill="#F8FAFC" stroke="#CBD5E1"/>
      <text x="480" y="62" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#4F46E5">大厂边角与小语种</text>
      <text x="480" y="88" font-family="PingFang SC, sans-serif" font-size="13" fill="#475569">日/西本地化 + 老需求AI化</text>
    </g>
  </g>

  <!-- Right: Blue-Ocean Backlinks -->
  <g transform="translate(866, 200)" filter="url(#cardShadow)">
    <rect width="650" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">稀缺外链破局：跳出 AI 导航站内卷</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">所有人提交同一批导航站 = 零差异化；跨行业寻找有真实用户的引用场景</text>

    <!-- Red ocean vs Blue ocean -->
    <rect x="36" y="104" width="578" height="92" rx="14" fill="#FEF2F2" stroke="#FECACA"/>
    <text x="58" y="138" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#B91C1C">✕ 拥挤红海：只盯着圈内 AI 图片/视频站抄导航外链</text>
    <text x="58" y="170" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#7F1D1D">→ 同行外链高度重合，拼到最后既无差异，也带不来真实目标用户</text>

    <rect x="36" y="212" width="578" height="232" rx="16" fill="#F0FDFA" stroke="#5EEAD4" stroke-width="1.5"/>
    <text x="58" y="248" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#0F766E">✓ 蓝海拆解法：跨行业找参照 + 按 7 类内容载体分发</text>
    <text x="58" y="280" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#134E4A">• 跨出 AI 圈：研究传统软件、教育、科研、成熟出海公司公开外链</text>
    <text x="58" y="308" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#134E4A">• 举例：面向教师的 AI 工具 → 挖传统教学测验工具的教师博客引用</text>
    <g transform="translate(58, 330)">
      <rect x="0" y="0" width="124" height="36" rx="8" fill="#FFFFFF" stroke="#5EEAD4"/>
      <text x="62" y="23" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="600" fill="#0F766E">原创教程文案</text>
      <rect x="136" y="0" width="124" height="36" rx="8" fill="#FFFFFF" stroke="#5EEAD4"/>
      <text x="198" y="23" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="600" fill="#0F766E">图片/图表素材</text>
      <rect x="272" y="0" width="124" height="36" rx="8" fill="#FFFFFF" stroke="#5EEAD4"/>
      <text x="334" y="23" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="600" fill="#0F766E">视频/音频演示</text>
      <rect x="408" y="0" width="124" height="36" rx="8" fill="#FFFFFF" stroke="#5EEAD4"/>
      <text x="470" y="23" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="600" fill="#0F766E">数据报告引用</text>

      <rect x="0" y="48" width="170" height="36" rx="8" fill="#FFFFFF" stroke="#5EEAD4"/>
      <text x="85" y="71" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="600" fill="#0F766E">字体/设计资源库</text>
      <rect x="182" y="48" width="170" height="36" rx="8" fill="#FFFFFF" stroke="#5EEAD4"/>
      <text x="267" y="71" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="600" fill="#0F766E">开源代码 / Skill / MCP</text>
      <rect x="364" y="48" width="168" height="36" rx="8" fill="#0D9488"/>
      <text x="448" y="71" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="700" fill="#FFFFFF">沉淀自有外链库</text>
    </g>

    <!-- Quality rules -->
    <rect x="36" y="464" width="578" height="90" rx="14" fill="#0F172A"/>
    <text x="58" y="498" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#5EEAD4">外链判断标准：真实引荐流量 + 主题相关性 &gt; 盲目看 DR</text>
    <text x="58" y="528" font-family="PingFang SC, sans-serif" font-size="14" fill="#CBD5E1">新站上线即稳步积累；已自然出单的主力站再集中投入 PR / Guest Post 等预算</text>
  </g>
"""
    return wrap_svg(
        "找词与外链",
        "11 种找词方法与稀缺外链建设：用结构化思考发现蓝海",
        "词根五层拆解找准用户意图，跨行业挖掘同行尚未察觉的高相关外链渠道",
        body,
    )


def svg_04_funnel() -> str:
    body = """
  <!-- Left: Full Conversion Funnel + 4-Dimension Drilldown -->
  <g transform="translate(84, 200)" filter="url(#cardShadow)">
    <rect width="730" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">转化漏斗显微镜：拆解每一步的真实流失</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">有流量却不赚钱？别瞎改支付弹窗，先按「渠道 × 国家 × 设备 × 内页」四维下钻</text>

    <!-- Funnel steps -->
    <g transform="translate(36, 108)">
      <rect x="0" y="0" width="658" height="58" rx="12" fill="#EFF6FF" stroke="#93C5FD"/>
      <text x="24" y="35" font-family="PingFang SC, sans-serif" font-size="15.5" font-weight="700" fill="#1E3A8A">1. 访客进站 (landing_view)</text>
      <text x="634" y="35" text-anchor="end" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#3B82F6">检查不同入口页意图匹配</text>

      <rect x="14" y="72" width="630" height="58" rx="12" fill="#F0FDFA" stroke="#5EEAD4"/>
      <text x="38" y="107" font-family="PingFang SC, sans-serif" font-size="15.5" font-weight="700" fill="#134E4A">2. 触发与注册 (signup_success)</text>
      <text x="620" y="107" text-anchor="end" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#0D9488">区分「没看到 / 没点 / 登录失败」</text>

      <rect x="28" y="144" width="602" height="58" rx="12" fill="#EEF2FF" stroke="#A5B4FC"/>
      <text x="52" y="179" font-family="PingFang SC, sans-serif" font-size="15.5" font-weight="700" fill="#312E81">3. 首次试用成功 (generation)</text>
      <text x="606" y="179" text-anchor="end" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#4F46E5">排查弱网上传失败 / 移动端卡顿</text>

      <rect x="42" y="216" width="574" height="58" rx="12" fill="#FFFBEB" stroke="#FCD34D"/>
      <text x="66" y="251" font-family="PingFang SC, sans-serif" font-size="15.5" font-weight="700" fill="#78350F">4. 创建订单 (checkout_start)</text>
      <text x="592" y="251" text-anchor="end" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#D97706">付费提示时机 · 积分与权益清晰度</text>

      <rect x="56" y="288" width="546" height="58" rx="12" fill="#FFF7ED" stroke="#FDBA74"/>
      <text x="80" y="323" font-family="PingFang SC, sans-serif" font-size="15.5" font-weight="700" fill="#7C2D12">5. 支付成功 (payment_ok)</text>
      <text x="578" y="323" text-anchor="end" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#EA580C">本地支付方式 · 手机端跳回闭环</text>
    </g>

    <rect x="36" y="482" width="658" height="72" rx="14" fill="#0F172A"/>
    <text x="58" y="514" font-family="PingFang SC, sans-serif" font-size="15.5" font-weight="700" fill="#5EEAD4">关键原则：先精确定义问题，再动手改版</text>
    <text x="58" y="539" font-family="PingFang SC, sans-serif" font-size="13.5" fill="#CBD5E1">把「不赚钱」改写为「某内页移动端用户注册后上传失败」→ 改法立刻显而易见</text>
  </g>

  <!-- Right: Pricing Experiments & A/B Rules -->
  <g transform="translate(846, 200)" filter="url(#cardShadow)">
    <rect width="670" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">定价与 A/B 实验：别只看转化率，要算总收入</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">订阅并非唯一解，根据用户频次与使用场景设计方案，再用实验说话</text>

    <!-- Case 1: Credits vs Subscription -->
    <rect x="36" y="106" width="598" height="148" rx="16" fill="#F0FDFA" stroke="#5EEAD4"/>
    <text x="58" y="140" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#0F766E">真实实验 1 · 工作日办公场景：订阅 → 一次性积分包</text>
    <text x="58" y="170" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#134E4A">• 洞察：GSC 周一至周五搜索明显高于周末 → 用户为办公报销场景</text>
    <text x="58" y="198" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#134E4A">• 动作：尽管竞品全用订阅，仍实验改默认积分包 → 转化率与订单量上升</text>
    <text x="58" y="226" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="700" fill="#0D9488">启示：低频或报销场景适合按次/积分包；高频重复任务再推订阅</text>

    <!-- Case 2: Price Elasticity -->
    <rect x="36" y="272" width="598" height="130" rx="16" fill="#FFFBEB" stroke="#FCD34D"/>
    <text x="58" y="306" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#B45309">价格弹性示例：订单少了 40%，总收入反而高出 20.6%</text>
    <g transform="translate(58, 324)">
      <rect x="0" y="0" width="260" height="58" rx="10" fill="#FFFFFF" stroke="#FDE68A"/>
      <text x="130" y="25" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" fill="#78350F">方案 A：$9.9 × 100 单</text>
      <text x="130" y="48" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#92400E">收入 $990</text>

      <rect x="294" y="0" width="260" height="58" rx="10" fill="#D97706"/>
      <text x="424" y="25" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" fill="#FEF3C7">方案 B：$19.9 × 60 单</text>
      <text x="424" y="48" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#FFFFFF">收入 $1,194 (+20.6%)</text>
    </g>

    <!-- A/B Guardrails -->
    <rect x="36" y="420" width="598" height="134" rx="16" fill="#F8FAFC" stroke="#CBD5E1"/>
    <text x="58" y="454" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#0F172A">A/B 实验防踩坑三原则</text>
    <text x="58" y="484" font-family="PingFang SC, sans-serif" font-size="14" fill="#334155">1. 每次只改一个变量，按用户标识稳定分流（避免同一人看到不同价）</text>
    <text x="58" y="510" font-family="PingFang SC, sans-serif" font-size="14" fill="#334155">2. 流量小勿凭一两天波动下结论，结合访谈、录屏、错误日志排查 Bug</text>
    <text x="58" y="536" font-family="PingFang SC, sans-serif" font-size="14" fill="#334155">3. 主指标看「每访客净收入」，护栏指标盯紧退款率、失败率与 API 成本</text>
  </g>
"""
    return wrap_svg(
        "冷启动与转化",
        "转化漏斗与定价实验：把流量真正变成留得住的利润",
        "四维下钻定位真实卡点，用 11 个埋点事件与严谨 A/B 测试代替拍脑袋改版",
        body,
    )


def svg_05_fleet_automation() -> str:
    body = """
  <!-- Left: 4-Role Site Matrix -->
  <g transform="translate(84, 200)" filter="url(#cardShadow)">
    <rect width="680" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">站群资源调度：别给所有站点平均分配精力</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">明确每个站在矩阵里的角色，预算只砸向「已出单、有人用、低维护」的站点</text>

    <g transform="translate(36, 108)">
      <rect x="0" y="0" width="294" height="178" rx="16" fill="#F0FDFA" stroke="#0D9488" stroke-width="2"/>
      <text x="22" y="38" font-family="PingFang SC, sans-serif" font-size="19" font-weight="700" fill="#0F766E">1. 主力站（最高优先级）</text>
      <text x="22" y="72" font-family="PingFang SC, sans-serif" font-size="14" fill="#134E4A">• 已自然出单，主力站贡献 ~50% 收入</text>
      <text x="22" y="100" font-family="PingFang SC, sans-serif" font-size="14" fill="#134E4A">• 优先分配内页、外链与付费推广预算</text>
      <text x="22" y="128" font-family="PingFang SC, sans-serif" font-size="14" fill="#134E4A">• 重点保障线上稳定与支付/客服体验</text>

      <rect x="314" y="0" width="294" height="178" rx="16" fill="#EEF2FF" stroke="#A5B4FC"/>
      <text x="336" y="38" font-family="PingFang SC, sans-serif" font-size="19" font-weight="700" fill="#4338CA">2. 引流站（生态入口）</text>
      <text x="336" y="72" font-family="PingFang SC, sans-serif" font-size="14" fill="#312E81">• 承接通用长期需求（如去背景等工具）</text>
      <text x="336" y="100" font-family="PingFang SC, sans-serif" font-size="14" fill="#312E81">• 不强求早期直接盈利</text>
      <text x="336" y="128" font-family="PingFang SC, sans-serif" font-size="14" fill="#312E81">• 负责积累流量池为新站导流冷启</text>

      <rect x="0" y="198" width="294" height="178" rx="16" fill="#FFFBEB" stroke="#FCD34D"/>
      <text x="22" y="236" font-family="PingFang SC, sans-serif" font-size="19" font-weight="700" fill="#B45309">3. 实验站（验证假设）</text>
      <text x="22" y="270" font-family="PingFang SC, sans-serif" font-size="14" fill="#78350F">• 专门低成本测试找词方法是否成立</text>
      <text x="22" y="298" font-family="PingFang SC, sans-serif" font-size="14" fill="#78350F">• 跑通一次方法后即沉淀为可复用 SOP</text>
      <text x="22" y="326" font-family="PingFang SC, sans-serif" font-size="14" fill="#78350F">• 无固定维护成本可保留观察自然增长</text>

      <rect x="314" y="198" width="294" height="178" rx="16" fill="#F8FAFC" stroke="#CBD5E1"/>
      <text x="336" y="236" font-family="PingFang SC, sans-serif" font-size="19" font-weight="700" fill="#334155">4. 止损边界（低耗观察）</text>
      <text x="336" y="270" font-family="PingFang SC, sans-serif" font-size="14" fill="#475569">• 「停止新增预算」≠「立即关站」</text>
      <text x="336" y="298" font-family="PingFang SC, sans-serif" font-size="14" fill="#475569">• 若无收入先停买外链，留着观察权重</text>
      <text x="336" y="326" font-family="PingFang SC, sans-serif" font-size="14" fill="#475569">• 仅当域名/API 成本超价值时再裁撤</text>
    </g>

    <rect x="36" y="504" width="608" height="52" rx="12" fill="#0F172A"/>
    <text x="340" y="536" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15.5" font-weight="700" fill="#F8FAFC">终极长期站 4 条件：擅长 × 持续付费 × 可长期稳定 × 不绑死地理地点</text>
  </g>

  <!-- Right: AI Automation Boundary -->
  <g transform="translate(796, 200)" filter="url(#cardShadow)">
    <rect width="720" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">AI 自动化边界：别把「提高效率」误当成赚钱</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">还没赚到钱之前别沉迷写建站框架；自动化只用来放大已经手工跑通的流程</text>

    <!-- Human zone -->
    <rect x="36" y="106" width="648" height="184" rx="16" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1.5"/>
    <text x="58" y="140" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#C2410C">保留人工判断区（培养盘感与市场直觉）</text>
    <text x="58" y="172" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#7C2D12">• 手动看站与拆解同行：保持对行业变化、用户痛点和好产品的体感</text>
    <text x="58" y="200" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#7C2D12">• 手动找词与意图判断：确认搜索结果背后是不是真实工具需求</text>
    <text x="58" y="228" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#7C2D12">• 设定目标边界与验收标准：让 AI 写代码/文案前先把约束条件讲清</text>
    <text x="58" y="262" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="700" fill="#EA580C">进阶方向：手工跑通并积累判断标准后，再逐步沉淀成个人 Skill</text>

    <!-- AI Automation zone -->
    <rect x="36" y="308" width="648" height="172" rx="16" fill="#F0FDFA" stroke="#5EEAD4" stroke-width="1.5"/>
    <text x="58" y="342" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#0F766E">交给 AI 与脚本区（规则明确的高频重复动作）</text>
    <text x="58" y="374" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#134E4A">• 上内页与多语言落地：按已验证结构生成内页，人工抽查去除 AI 味与幻觉</text>
    <text x="58" y="402" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#134E4A">• 稳定节奏提交合规外链：先人工筛掉无关/禁自动化平台，再批量省力执行</text>
    <text x="58" y="430" font-family="PingFang SC, sans-serif" font-size="14.5" fill="#134E4A">• 数据埋点与监控周报：Codex 实现 50/50 分流、收集 GSC/Sitemap 异常</text>
    <text x="58" y="460" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="700" fill="#0D9488">警醒：不要拿一张词表直接让 AI 批量生成几百个毫无价值的薄页面</text>

    <!-- Warning footer -->
    <rect x="36" y="498" width="648" height="58" rx="12" fill="#0F172A"/>
    <text x="360" y="532" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15.5" font-weight="700" fill="#FBBF24">顺序铁律：先手工跑通「找词 → 上线 → 首单」闭环，再用自动化提效</text>
  </g>
"""
    return wrap_svg(
        "站群与自动化",
        "站群管理与 AI 自动化：做大之前先跑通一个赚钱闭环",
        "把 80% 精力集中在赚钱主力站，只将「已验证的重复 SOP」交给 AI 执行",
        body,
    )


ILLUSTRATIONS = [
    ("00-longmen-roadmap", svg_00_roadmap),
    ("01-new-vs-old-keywords", svg_01_new_vs_old),
    ("02-competitor-dissection", svg_02_competitor),
    ("03-keywords-and-backlinks", svg_03_keywords_backlinks),
    ("04-cold-start-funnel", svg_04_funnel),
    ("05-fleet-and-automation", svg_05_fleet_automation),
]


def main() -> None:
    SVG_DIR.mkdir(parents=True, exist_ok=True)
    IMG_DIR.mkdir(parents=True, exist_ok=True)

    for name, fn in ILLUSTRATIONS:
        svg_path = SVG_DIR / f"{name}.svg"
        png_path = IMG_DIR / f"{name}.png"
        svg_path.write_text(fn(), encoding="utf-8")
        subprocess.run(
            ["rsvg-convert", "-w", "1600", "-h", "900", str(svg_path), "-o", str(png_path)],
            check=True,
        )
        print(f"Generated {png_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
