#!/usr/bin/env python3
"""Generate cohesive popular-science header illustrations (SVG + 1600x900 PNG) for key docs."""

from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent.parent / "kbs" / "lean-startup"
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
    <linearGradient id="navyGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1E293B"/>
      <stop offset="100%" stop-color="#0F172A"/>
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

  <!-- Ambient science glows -->
  <circle cx="1320" cy="180" r="340" fill="url(#glowTeal)"/>
  <circle cx="240" cy="740" r="320" fill="url(#glowOrange)"/>

  <!-- Top editorial frame & header -->
  <rect x="48" y="40" width="1504" height="820" rx="28" fill="none" stroke="#CBD5E1" stroke-width="1.5" opacity="0.7"/>
  <rect x="84" y="76" width="132" height="36" rx="18" fill="#0F172A"/>
  <text x="150" y="100" text-anchor="middle" font-family="{FONT}" font-size="16" font-weight="600" fill="#F8FAFC" letter-spacing="1">{tag}</text>

  <text x="236" y="103" font-family="{FONT}" font-size="34" font-weight="700" fill="#0F172A">{title}</text>
  <text x="84" y="144" font-family="{FONT}" font-size="20" font-weight="400" fill="#475569">{subtitle}</text>

  <line x1="84" y1="168" x2="1516" y2="168" stroke="#E2E8F0" stroke-width="1.5"/>

{body}

  <!-- Subtle bottom footer -->
  <text x="84" y="832" font-family="{FONT}" font-size="15" fill="#64748B">轻资产创业实战知识库 · 科普图解系列</text>
  <text x="1516" y="832" text-anchor="end" font-family="{MONO}" font-size="14" fill="#94A3B8">ACTION &gt; PERFECTION · DATA &gt; OPINION</text>
</svg>
"""


def svg_00_readme() -> str:
    body = """
  <!-- Connecting trajectory curve -->
  <path d="M 220 500 C 420 500, 420 340, 560 340 C 700 340, 700 500, 860 500 C 1020 500, 1020 320, 1180 320 C 1300 320, 1340 270, 1410 245"
        fill="none" stroke="#0D9488" stroke-width="5" stroke-dasharray="12 8" marker-end="url(#arrowTeal)"/>

  <!-- Stage 1 -->
  <g transform="translate(105, 360)" filter="url(#cardShadow)">
    <rect width="265" height="275" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <rect width="265" height="10" rx="5" fill="url(#orangeGrad)"/>
    <circle cx="132" cy="86" r="44" fill="#FFF7ED" stroke="#FDBA74" stroke-width="2"/>
    <!-- Magnifying glass icon -->
    <circle cx="126" cy="80" r="20" fill="none" stroke="#EA580C" stroke-width="4.5"/>
    <line x1="140" y1="94" x2="158" y2="112" stroke="#EA580C" stroke-width="5.5" stroke-linecap="round"/>
    <circle cx="126" cy="80" r="7" fill="#FB923C" opacity="0.4"/>
    <rect x="90" y="144" width="84" height="24" rx="12" fill="#FFEDD5"/>
    <text x="132" y="161" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#C2410C">STAGE 01</text>
    <text x="132" y="198" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="24" font-weight="700" fill="#0F172A">需求验证</text>
    <text x="132" y="226" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" fill="#475569">还在想法阶段</text>
    <text x="132" y="250" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="600" fill="#EA580C">确认「有人真要」</text>
  </g>

  <!-- Stage 2 -->
  <g transform="translate(430, 210)" filter="url(#cardShadow)">
    <rect width="265" height="275" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <rect width="265" height="10" rx="5" fill="url(#amberGrad)"/>
    <circle cx="132" cy="86" r="44" fill="#FEFCE8" stroke="#FDE047" stroke-width="2"/>
    <!-- Lab flask icon -->
    <path d="M 122 58 L 142 58 M 126 58 L 126 74 L 110 105 C 108 109 111 113 115 113 L 149 113 C 153 113 156 109 154 105 L 138 74 L 138 58"
          fill="none" stroke="#D97706" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>
    <path d="M 116 96 L 148 96 L 152 106 C 153 109 151 111 148 111 L 116 111 C 113 111 111 109 112 106 Z" fill="#FBBF24" opacity="0.65"/>
    <rect x="90" y="144" width="84" height="24" rx="12" fill="#FEF3C7"/>
    <text x="132" y="161" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#B45309">STAGE 02</text>
    <text x="132" y="198" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="24" font-weight="700" fill="#0F172A">市场测试</text>
    <text x="132" y="226" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" fill="#475569">有了 MVP 原型</text>
    <text x="132" y="250" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="600" fill="#D97706">验证规模与定价</text>
  </g>

  <!-- Stage 3 -->
  <g transform="translate(755, 360)" filter="url(#cardShadow)">
    <rect width="265" height="275" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <rect width="265" height="10" rx="5" fill="url(#tealGrad)"/>
    <circle cx="132" cy="86" r="44" fill="#F0FDFA" stroke="#5EEAD4" stroke-width="2"/>
    <!-- Network / Viral icon -->
    <circle cx="132" cy="86" r="10" fill="#0D9488"/>
    <circle cx="106" cy="70" r="6" fill="#14B8A6"/>
    <circle cx="158" cy="70" r="6" fill="#14B8A6"/>
    <circle cx="106" cy="104" r="6" fill="#14B8A6"/>
    <circle cx="158" cy="104" r="6" fill="#14B8A6"/>
    <line x1="132" y1="86" x2="106" y2="70" stroke="#0D9488" stroke-width="3"/>
    <line x1="132" y1="86" x2="158" y2="70" stroke="#0D9488" stroke-width="3"/>
    <line x1="132" y1="86" x2="106" y2="104" stroke="#0D9488" stroke-width="3"/>
    <line x1="132" y1="86" x2="158" y2="104" stroke="#0D9488" stroke-width="3"/>
    <rect x="90" y="144" width="84" height="24" rx="12" fill="#CCFBF1"/>
    <text x="132" y="161" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#0F766E">STAGE 03</text>
    <text x="132" y="198" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="24" font-weight="700" fill="#0F172A">营销获客</text>
    <text x="132" y="226" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" fill="#475569">找到 PMF 之后</text>
    <text x="132" y="250" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="600" fill="#0D9488">低成本自增长引擎</text>
  </g>

  <!-- Stage 4 -->
  <g transform="translate(1080, 210)" filter="url(#cardShadow)">
    <rect width="265" height="275" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <rect width="265" height="10" rx="5" fill="url(#indigoGrad)"/>
    <circle cx="132" cy="86" r="44" fill="#EEF2FF" stroke="#A5B4FC" stroke-width="2"/>
    <!-- Precision Gear + Trend icon -->
    <circle cx="122" cy="90" r="16" fill="none" stroke="#4F46E5" stroke-width="4.5" stroke-dasharray="6 4"/>
    <circle cx="122" cy="90" r="6" fill="#4F46E5"/>
    <circle cx="148" cy="74" r="11" fill="none" stroke="#6366F1" stroke-width="3.5" stroke-dasharray="5 3"/>
    <circle cx="148" cy="74" r="4" fill="#6366F1"/>
    <rect x="90" y="144" width="84" height="24" rx="12" fill="#E0E7FF"/>
    <text x="132" y="161" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#4338CA">STAGE 04</text>
    <text x="132" y="198" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="24" font-weight="700" fill="#0F172A">运营体系</text>
    <text x="132" y="226" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" fill="#475569">开始规模化扩张</text>
    <text x="132" y="250" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="600" fill="#4F46E5">SOP 自动化与复制</text>
  </g>

  <!-- Rocket launch icon at top right -->
  <g transform="translate(1415, 200) rotate(32)">
    <path d="M 0 -40 C 18 -15, 18 20, 12 36 L -12 36 C -18 20, -18 -15, 0 -40 Z" fill="url(#navyGrad)"/>
    <circle cx="0" cy="-6" r="7" fill="#38BDF8"/>
    <path d="M -12 18 L -24 36 L -10 34 Z" fill="#F97316"/>
    <path d="M 12 18 L 24 36 L 10 34 Z" fill="#F97316"/>
    <path d="M -7 38 L 0 58 L 7 38 Z" fill="#FBBF24"/>
  </g>

  <!-- Bottom 6-step scientific workflow strip -->
  <g transform="translate(105, 680)" filter="url(#softShadow)">
    <rect width="1390" height="108" rx="18" fill="#0F172A"/>
    <text x="34" y="42" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#5EEAD4">科学决策闭环 · 每个决策都不凭感觉</text>
    <g transform="translate(34, 62)">
      <rect x="0" y="0" width="185" height="30" rx="8" fill="#1E293B" stroke="#334155"/>
      <text x="92" y="20" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" fill="#F8FAFC">1. 提出可验证假设</text>
      <path d="M 193 15 L 213 15" stroke="#5EEAD4" stroke-width="2" marker-end="url(#arrowTeal)"/>

      <rect x="223" y="0" width="185" height="30" rx="8" fill="#1E293B" stroke="#334155"/>
      <text x="315" y="20" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" fill="#F8FAFC">2. 设计最小实验</text>
      <path d="M 416 15 L 436 15" stroke="#5EEAD4" stroke-width="2" marker-end="url(#arrowTeal)"/>

      <rect x="446" y="0" width="185" height="30" rx="8" fill="#1E293B" stroke="#334155"/>
      <text x="538" y="20" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" fill="#F8FAFC">3. 快速冲刺执行</text>
      <path d="M 639 15 L 659 15" stroke="#5EEAD4" stroke-width="2" marker-end="url(#arrowTeal)"/>

      <rect x="669" y="0" width="185" height="30" rx="8" fill="#1E293B" stroke="#334155"/>
      <text x="761" y="20" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" fill="#F8FAFC">4. 收集真实数据</text>
      <path d="M 862 15 L 882 15" stroke="#5EEAD4" stroke-width="2" marker-end="url(#arrowTeal)"/>

      <rect x="892" y="0" width="205" height="30" rx="8" fill="#0D9488"/>
      <text x="994" y="20" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" font-weight="700" fill="#FFFFFF">5. 继续 / 调整 / 放弃</text>
      <path d="M 1105 15 L 1125 15" stroke="#5EEAD4" stroke-width="2" marker-end="url(#arrowTeal)"/>

      <rect x="1135" y="0" width="185" height="30" rx="8" fill="#1E293B" stroke="#334155"/>
      <text x="1227" y="20" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" fill="#F8FAFC">6. 沉淀学习日志</text>
    </g>
  </g>
"""
    return wrap_svg(
        "科普总览",
        "轻资产创业实战路线图：从想法到可扩展系统的四步实验法",
        "核心理念不是「不花钱」，而是用最小实验成本换取确定性，拒绝沉没成本绑架",
        body,
    )


def svg_00_asset_light() -> str:
    body = """
  <!-- Left Card: Heavy vs Light Physics Lever -->
  <g transform="translate(84, 200)" filter="url(#cardShadow)">
    <rect width="700" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">物理隐喻：杠杆思维 vs 沉没成本陷阱</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">核心定义：在没有确定性之前，保持最大灵活性</text>

    <!-- Heavy trap zone -->
    <rect x="36" y="102" width="628" height="170" rx="16" fill="#FEF2F2" stroke="#FECACA" stroke-width="1.5"/>
    <text x="58" y="135" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#B91C1C">重资产模式：固定成本锁死（设备 / 场地 / 囤库存）</text>
    <!-- Heavy anchor blocks -->
    <g transform="translate(64, 158)">
      <rect x="0" y="22" width="76" height="62" rx="8" fill="#94A3B8"/>
      <rect x="18" y="6" width="40" height="16" rx="4" fill="#64748B"/>
      <text x="38" y="58" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" font-weight="700" fill="#FFFFFF">设备</text>
      <rect x="96" y="22" width="76" height="62" rx="8" fill="#94A3B8"/>
      <text x="134" y="58" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" font-weight="700" fill="#FFFFFF">库存</text>
      <rect x="192" y="22" width="76" height="62" rx="8" fill="#94A3B8"/>
      <text x="230" y="58" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" font-weight="700" fill="#FFFFFF">自建</text>
      <path d="M 296 52 L 350 52" stroke="#DC2626" stroke-width="3" marker-end="url(#arrowOrange)"/>
      <text x="372" y="44" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#991B1B">沉没成本巨大</text>
      <text x="372" y="70" font-family="PingFang SC, sans-serif" font-size="14" fill="#B91C1C">一旦判断失误，船大难掉头</text>
    </g>

    <!-- Light lever zone -->
    <rect x="36" y="294" width="628" height="256" rx="16" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.5"/>
    <text x="58" y="328" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#0F766E">轻资产杠杆：用 10% 投入撬动 100% 结果</text>

    <!-- Lever diagram -->
    <g transform="translate(65, 355)">
      <!-- Fulcrum triangle -->
      <polygon points="220,145 190,180 250,180" fill="#0F172A"/>
      <text x="220" y="172" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="12" font-weight="700" fill="#5EEAD4">支点</text>
      <!-- Tilted lever beam -->
      <line x1="60" y1="90" x2="365" y2="165" stroke="#0D9488" stroke-width="10" stroke-linecap="round"/>
      <!-- Small input (right) -->
      <circle cx="355" cy="135" r="24" fill="url(#orangeGrad)"/>
      <text x="355" y="140" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" font-weight="700" fill="#FFFFFF">10%</text>
      <text x="355" y="102" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" font-weight="600" fill="#C2410C">轻量实验投入</text>
      <!-- Large output lifted (left) -->
      <circle cx="88" cy="52" r="46" fill="url(#tealGrad)"/>
      <text x="88" y="50" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#FFFFFF">100%</text>
      <text x="88" y="72" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="12" fill="#CCFBF1">可复制增长</text>

      <!-- Four leverage badges on right -->
      <g transform="translate(396, 6)">
        <rect x="0" y="0" width="198" height="36" rx="10" fill="#FFFFFF" stroke="#5EEAD4"/>
        <text x="99" y="23" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="600" fill="#0F766E">① 产品杠杆（零边际成本）</text>
        <rect x="0" y="46" width="198" height="36" rx="10" fill="#FFFFFF" stroke="#5EEAD4"/>
        <text x="99" y="69" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="600" fill="#0F766E">② 流量杠杆（内容复利）</text>
        <rect x="0" y="92" width="198" height="36" rx="10" fill="#FFFFFF" stroke="#5EEAD4"/>
        <text x="99" y="115" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="600" fill="#0F766E">③ 信任杠杆（口碑背书）</text>
        <rect x="0" y="138" width="198" height="36" rx="10" fill="#FFFFFF" stroke="#5EEAD4"/>
        <text x="99" y="161" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13.5" font-weight="600" fill="#0F766E">④ 资本杠杆（预售融资）</text>
      </g>
    </g>
  </g>

  <!-- Right Card: 4 Levels & Validation Pyramid -->
  <g transform="translate(816, 200)" filter="url(#cardShadow)">
    <rect width="700" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">进化阶梯：轻资产创业的四个层次</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">验证金字塔：每层验证通过后，才进入下一层投入</text>

    <!-- 4 ascending stepped cards -->
    <g transform="translate(36, 106)">
      <rect x="0" y="0" width="628" height="84" rx="14" fill="#EEF2FF" stroke="#C7D2FE"/>
      <rect x="16" y="18" width="84" height="48" rx="10" fill="#4F46E5"/>
      <text x="58" y="48" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#FFFFFF">Level 4</text>
      <text x="120" y="38" font-family="PingFang SC, sans-serif" font-size="19" font-weight="700" fill="#1E1B4B">系统化复制 · 流程 SOP × 数据驱动 × 模块化</text>
      <text x="120" y="64" font-family="PingFang SC, sans-serif" font-size="14" fill="#4338CA">不依赖单个能人，跑通的路径写成文档即可快速复制（如麦当劳标准体系）</text>

      <rect x="0" y="98" width="628" height="84" rx="14" fill="#F0FDFA" stroke="#99F6E4"/>
      <rect x="16" y="116" width="84" height="48" rx="10" fill="#0D9488"/>
      <text x="58" y="146" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#FFFFFF">Level 3</text>
      <text x="120" y="136" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#134E4A">杠杆思维 · 把「做一次」升级为「做一次用 N 次」</text>
      <text x="120" y="162" font-family="PingFang SC, sans-serif" font-size="14" fill="#0F766E">代码、内容、SOP、渠道都是可复利资产，睡着时也在创造价值</text>

      <rect x="0" y="196" width="628" height="84" rx="14" fill="#FFFBEB" stroke="#FDE68A"/>
      <rect x="16" y="214" width="84" height="48" rx="10" fill="#D97706"/>
      <text x="58" y="244" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#FFFFFF">Level 2</text>
      <text x="120" y="234" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#78350F">验证优先 · 访谈 → 着陆页 → MVP → 完整产品</text>
      <text x="120" y="260" font-family="PingFang SC, sans-serif" font-size="14" fill="#B45309">超过 1 万元或 1 周的投入前，必须先跑通一个轻量验证实验</text>

      <rect x="0" y="294" width="628" height="84" rx="14" fill="#FFF7ED" stroke="#FED7AA"/>
      <rect x="16" y="312" width="84" height="48" rx="10" fill="#EA580C"/>
      <text x="58" y="342" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#FFFFFF">Level 1</text>
      <text x="120" y="332" font-family="PingFang SC, sans-serif" font-size="19" font-weight="700" fill="#7C2D12">借用资源 · 借平台流量、云服务与第三方工具</text>
      <text x="120" y="358" font-family="PingFang SC, sans-serif" font-size="14" fill="#C2410C">只自建核心竞争力，非核心环节全部外包或采用按需付费服务</text>
    </g>

    <!-- Formula bar -->
    <rect x="36" y="504" width="628" height="54" rx="12" fill="#0F172A"/>
    <text x="350" y="537" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#F8FAFC">轻资产公式 ＝ 快速验证 × 杠杆思维 × 系统复制</text>
  </g>
"""
    return wrap_svg(
        "核心认知",
        "轻资产创业的本质：在不确定性中保持最大灵活性",
        "轻资产 ≠ 不花钱或自己全干，而是把钱花在「买认知」和「高杠杆验证」上",
        body,
    )


def svg_00_lean_startup() -> str:
    body = """
  <!-- Left: Build-Measure-Learn Scientific Flywheel -->
  <g transform="translate(84, 200)" filter="url(#cardShadow)">
    <rect width="740" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">精益科学飞轮：Build → Measure → Learn</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">核心转变：从「按商业计划书闭门执行」转向「快速验证一系列假设」</text>

    <!-- Circular Flywheel -->
    <g transform="translate(370, 345)">
      <circle cx="0" cy="0" r="185" fill="none" stroke="#E2E8F0" stroke-width="26"/>
      <!-- 3 colored arcs -->
      <path d="M 0 -185 A 185 185 0 0 1 160 92" fill="none" stroke="#0D9488" stroke-width="26" stroke-linecap="round"/>
      <path d="M 160 92 A 185 185 0 0 1 -160 92" fill="none" stroke="#F97316" stroke-width="26" stroke-linecap="round"/>
      <path d="M -160 92 A 185 185 0 0 1 0 -185" fill="none" stroke="#4F46E5" stroke-width="26" stroke-linecap="round"/>

      <!-- Center hub -->
      <circle cx="0" cy="0" r="95" fill="#0F172A"/>
      <text x="0" y="-12" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#5EEAD4">最小循环周期</text>
      <text x="0" y="16" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" fill="#E2E8F0">越快转完一圈</text>
      <text x="0" y="38" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" fill="#E2E8F0">越早避开风险</text>

      <!-- Node 1: IDEA -> BUILD (Top) -->
      <g transform="translate(-115, -238)">
        <rect width="230" height="86" rx="16" fill="#FFFFFF" stroke="#0D9488" stroke-width="2.5" filter="url(#softShadow)"/>
        <text x="115" y="30" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#0F766E">1. BUILD 构建 MVP</text>
        <text x="115" y="54" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#475569">烟雾测试 / 单功能原型</text>
        <text x="115" y="74" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="12" fill="#0D9488">1-2周见用户，只做核心价值</text>
      </g>

      <!-- Node 2: MEASURE (Bottom Right) -->
      <g transform="translate(88, 72)">
        <rect width="230" height="86" rx="16" fill="#FFFFFF" stroke="#EA580C" stroke-width="2.5" filter="url(#softShadow)"/>
        <text x="115" y="30" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#C2410C">2. MEASURE 测量数据</text>
        <text x="115" y="54" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#475569">看「用户做不做」而非喜欢</text>
        <text x="115" y="74" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="12" fill="#EA580C">留存率 / 转化率 / 付费意愿</text>
      </g>

      <!-- Node 3: LEARN (Bottom Left) -->
      <g transform="translate(-318, 72)">
        <rect width="230" height="86" rx="16" fill="#FFFFFF" stroke="#4F46E5" stroke-width="2.5" filter="url(#softShadow)"/>
        <text x="115" y="30" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#4338CA">3. LEARN 验证学习</text>
        <text x="115" y="54" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#475569">对照阈值做客观决策</text>
        <text x="115" y="74" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="12" fill="#4F46E5">转向 Pivot vs 坚持 Persevere</text>
      </g>
    </g>
  </g>

  <!-- Right: Vanity vs Actionable + Decision Thresholds -->
  <g transform="translate(856, 200)" filter="url(#cardShadow)">
    <rect width="660" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">数据显微镜：别被「虚荣指标」欺骗</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">收集数据不是目的，做出「继续 / 调整 / 转向」决策才是</text>

    <!-- Comparison cards -->
    <g transform="translate(36, 104)">
      <rect x="0" y="0" width="284" height="205" rx="16" fill="#FEF2F2" stroke="#FECACA"/>
      <text x="20" y="36" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#B91C1C">✕ 虚荣指标（别只看这个）</text>
      <line x1="20" y1="52" x2="264" y2="52" stroke="#FCA5A5" stroke-width="1"/>
      <text x="20" y="84" font-family="PingFang SC, sans-serif" font-size="15" fill="#7F1D1D">• 累计总注册用户数</text>
      <text x="20" y="114" font-family="PingFang SC, sans-serif" font-size="15" fill="#7F1D1D">• 总下载量 / 安装量</text>
      <text x="20" y="144" font-family="PingFang SC, sans-serif" font-size="15" fill="#7F1D1D">• 页面浏览量（PV）</text>
      <text x="20" y="174" font-family="PingFang SC, sans-serif" font-size="15" fill="#7F1D1D">• 表面粉丝数量</text>

      <rect x="304" y="0" width="284" height="205" rx="16" fill="#F0FDFA" stroke="#99F6E4"/>
      <text x="324" y="36" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#0F766E">✓ 可操作指标（真信号）</text>
      <line x1="324" y1="52" x2="568" y2="52" stroke="#5EEAD4" stroke-width="1"/>
      <text x="324" y="84" font-family="PingFang SC, sans-serif" font-size="15" fill="#134E4A">• 次日 / 次周 / 月留存率</text>
      <text x="324" y="114" font-family="PingFang SC, sans-serif" font-size="15" fill="#134E4A">• DAU / MAU 活跃比值</text>
      <text x="324" y="144" font-family="PingFang SC, sans-serif" font-size="15" fill="#134E4A">• 核心漏斗付费转化率</text>
      <text x="324" y="174" font-family="PingFang SC, sans-serif" font-size="15" fill="#134E4A">• 净推荐值（NPS）</text>
    </g>

    <!-- Decision Thresholds -->
    <g transform="translate(36, 336)">
      <text x="0" y="20" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#0F172A">假设决策阈值示例（以次周留存率为例）</text>

      <rect x="0" y="38" width="588" height="54" rx="12" fill="#ECFDF5" stroke="#6EE7B7"/>
      <circle cx="28" cy="65" r="10" fill="#10B981"/>
      <text x="52" y="71" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#065F46">&gt; 40% → 需求成立 → 加大投入，扩展功能与获客</text>

      <rect x="0" y="104" width="588" height="54" rx="12" fill="#FFFBEB" stroke="#FCD34D"/>
      <circle cx="28" cy="131" r="10" fill="#F59E0B"/>
      <text x="52" y="137" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#78350F">20% ~ 40% → 有需求但体验差 → 优化核心流程</text>

      <rect x="0" y="170" width="588" height="54" rx="12" fill="#FEF2F2" stroke="#FCA5A5"/>
      <circle cx="28" cy="197" r="10" fill="#EF4444"/>
      <text x="52" y="203" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#991B1B">&lt; 20% → 假设不成立 → 果断转向（Pivot）或放弃</text>
    </g>
  </g>
"""
    return wrap_svg(
        "核心方法论",
        "精益创业核心理念：用最短实验周期验证商业假设",
        "Build-Measure-Learn 飞轮：把「猜测」变成「可测量的科学实验」",
        body,
    )


def svg_01_demand() -> str:
    body = """
  <!-- Left: CB Insights 42% Warning & Iceberg/Filter -->
  <g transform="translate(84, 200)" filter="url(#cardShadow)">
    <rect width="620" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">创业第一杀手：做了没人要的东西</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">CB Insights 创业失败原因统计 · 需求验证是一切的起点</text>

    <!-- Horizontal Bar Chart -->
    <g transform="translate(36, 110)">
      <text x="0" y="22" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#0F172A">42% · 没有市场需求（No Market Need）</text>
      <rect x="0" y="34" width="548" height="32" rx="8" fill="#F1F5F9"/>
      <rect x="0" y="34" width="460" height="32" rx="8" fill="url(#orangeGrad)"/>
      <text x="476" y="56" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#EA580C">Top 1 死因</text>

      <text x="0" y="102" font-family="PingFang SC, sans-serif" font-size="15" font-weight="600" fill="#334155">29% · 现金流耗尽（往往由第 1 项导致）</text>
      <rect x="0" y="114" width="548" height="24" rx="8" fill="#F1F5F9"/>
      <rect x="0" y="114" width="318" height="24" rx="8" fill="#64748B"/>

      <text x="0" y="172" font-family="PingFang SC, sans-serif" font-size="15" font-weight="600" fill="#334155">23% · 团队不匹配</text>
      <rect x="0" y="184" width="548" height="24" rx="8" fill="#F1F5F9"/>
      <rect x="0" y="184" width="252" height="24" rx="8" fill="#94A3B8"/>
    </g>

    <!-- True vs Fake Pain Points -->
    <g transform="translate(36, 344)">
      <rect x="0" y="0" width="264" height="206" rx="16" fill="#F0FDFA" stroke="#5EEAD4" stroke-width="1.5"/>
      <text x="20" y="34" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#0F766E">✓ 真问题（强信号）</text>
      <text x="20" y="70" font-family="PingFang SC, sans-serif" font-size="14" fill="#134E4A">• 用户正在主动找替代方案</text>
      <text x="20" y="100" font-family="PingFang SC, sans-serif" font-size="14" fill="#134E4A">• 愿意付出真金白银或时间</text>
      <text x="20" y="130" font-family="PingFang SC, sans-serif" font-size="14" fill="#134E4A">• 高频发生，现有方案很痛苦</text>
      <text x="20" y="160" font-family="PingFang SC, sans-serif" font-size="14" fill="#134E4A">• 谈到痛点时有明显情绪波动</text>
      <text x="20" y="190" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#0D9488">问「过去的行为」，不问未来</text>

      <rect x="284" y="0" width="264" height="206" rx="16" fill="#FEF2F2" stroke="#FECACA" stroke-width="1.5"/>
      <text x="304" y="34" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#B91C1C">✕ 伪需求（噪音陷阱）</text>
      <text x="304" y="70" font-family="PingFang SC, sans-serif" font-size="14" fill="#7F1D1D">• 朋友礼貌性夸奖「很不错」</text>
      <text x="304" y="100" font-family="PingFang SC, sans-serif" font-size="14" fill="#7F1D1D">• 问卷说需要，上线却不付费</text>
      <text x="304" y="130" font-family="PingFang SC, sans-serif" font-size="14" fill="#7F1D1D">• 偶尔遇到，现有方案凑合用</text>
      <text x="304" y="160" font-family="PingFang SC, sans-serif" font-size="14" fill="#7F1D1D">• 闭门开发 6 个月憋大招</text>
      <text x="304" y="190" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#DC2626">「说好」≠「真买单」</text>
    </g>
  </g>

  <!-- Right: 3-Level Sequential Validation Ladder -->
  <g transform="translate(736, 200)" filter="url(#cardShadow)">
    <rect width="780" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">需求验证三层闯关模型（严禁跳级）</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">必须按顺序逐级通关，跳过任何一步都是盲目冒险</text>

    <!-- Level 1 -->
    <g transform="translate(36, 108)">
      <rect width="708" height="126" rx="18" fill="#FFF7ED" stroke="#FDBA74" stroke-width="2"/>
      <rect x="20" y="22" width="110" height="82" rx="14" fill="url(#orangeGrad)"/>
      <text x="75" y="58" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#FFEDD5">LEVEL 1</text>
      <text x="75" y="84" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#FFFFFF">问题验证</text>
      <text x="152" y="44" font-family="PingFang SC, sans-serif" font-size="20" font-weight="700" fill="#7C2D12">这个问题真的存在吗？够不够痛？</text>
      <text x="152" y="74" font-family="PingFang SC, sans-serif" font-size="15" fill="#9A3412">方法：20~50 人深度访谈 · 观察真实工作流 · 竞品与搜索量</text>
      <text x="152" y="102" font-family="PingFang SC, sans-serif" font-size="14" font-weight="700" fill="#EA580C">过关线：≥70% 目标用户确认有痛点，且已有不完美的替代做法</text>
    </g>

    <path d="M 390 236 L 390 264" stroke="#334155" stroke-width="3" marker-end="url(#arrowNavy)"/>

    <!-- Level 2 -->
    <g transform="translate(36, 268)">
      <rect width="708" height="126" rx="18" fill="#F0FDFA" stroke="#5EEAD4" stroke-width="2"/>
      <rect x="20" y="22" width="110" height="82" rx="14" fill="url(#tealGrad)"/>
      <text x="75" y="58" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#CCFBF1">LEVEL 2</text>
      <text x="75" y="84" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#FFFFFF">方案验证</text>
      <text x="152" y="44" font-family="PingFang SC, sans-serif" font-size="20" font-weight="700" fill="#134E4A">我们的方案真能解决吗？用户会重复用吗？</text>
      <text x="152" y="74" font-family="PingFang SC, sans-serif" font-size="15" fill="#115E59">方法：概念原型 Mockup → 1~2 周极简 MVP → 追踪真实留存行为</text>
      <text x="152" y="102" font-family="PingFang SC, sans-serif" font-size="14" font-weight="700" fill="#0D9488">过关线：比现有方案明显更好用 · 次周留存率 &gt; 30% · NPS &gt; 0</text>
    </g>

    <path d="M 390 396 L 390 424" stroke="#334155" stroke-width="3" marker-end="url(#arrowNavy)"/>

    <!-- Level 3 -->
    <g transform="translate(36, 428)">
      <rect width="708" height="126" rx="18" fill="#EEF2FF" stroke="#A5B4FC" stroke-width="2"/>
      <rect x="20" y="22" width="110" height="82" rx="14" fill="url(#indigoGrad)"/>
      <text x="75" y="58" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#E0E7FF">LEVEL 3</text>
      <text x="75" y="84" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#FFFFFF">商业验证</text>
      <text x="152" y="44" font-family="PingFang SC, sans-serif" font-size="20" font-weight="700" fill="#1E1B4B">用户愿意真金白银付钱吗？商业模式可持续吗？</text>
      <text x="152" y="74" font-family="PingFang SC, sans-serif" font-size="15" fill="#312E81">方法：预售测试 / 付费转化实验 / 测算 LTV 与 CAC 单位经济模型</text>
      <text x="152" y="102" font-family="PingFang SC, sans-serif" font-size="14" font-weight="700" fill="#4F46E5">过关线：用户愿意付出成本（钱、时间、习惯改变）才是真需求</text>
    </g>
  </g>
"""
    return wrap_svg(
        "Stage 01",
        "需求验证理论框架：避开 42% 创业失败的首要陷阱",
        "先确认「真痛点存在」，再做「最小方案」，最后验证「付费意愿」",
        body,
    )


def svg_02_market() -> str:
    body = """
  <!-- Left: TAM / SAM / SOM Concentric Target Model -->
  <g transform="translate(84, 200)" filter="url(#cardShadow)">
    <rect width="680" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">三层市场靶心模型：市场到底够不够大？</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">需求验证确认「有人要」，市场测试确认「市场够大、能赚钱、可持续」</text>

    <!-- Concentric circles -->
    <g transform="translate(230, 340)">
      <circle cx="0" cy="0" r="185" fill="#EEF2FF" stroke="#818CF8" stroke-width="2.5"/>
      <text x="0" y="-145" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#3730A3">TAM 总潜在市场</text>
      <text x="0" y="-122" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#4F46E5">全球/全行业总规模</text>

      <circle cx="0" cy="36" r="130" fill="#CCFBF1" stroke="#14B8A6" stroke-width="2.5"/>
      <text x="0" y="-58" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#115E59">SAM 可服务市场</text>
      <text x="0" y="-36" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#0F766E">当前产品与区域能覆盖</text>

      <circle cx="0" cy="74" r="76" fill="url(#orangeGrad)"/>
      <text x="0" y="68" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#FFFFFF">SOM</text>
      <text x="0" y="92" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" font-weight="600" fill="#FFEDD5">3年实际可拿下</text>
    </g>

    <!-- Threshold criteria on right -->
    <g transform="translate(445, 165)">
      <rect x="0" y="0" width="200" height="106" rx="14" fill="#F8FAFC" stroke="#CBD5E1"/>
      <text x="16" y="30" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#3730A3">TAM 判断基准</text>
      <text x="16" y="56" font-family="PingFang SC, sans-serif" font-size="14" fill="#334155">&lt; 10 亿 → 天花板过低</text>
      <text x="16" y="80" font-family="PingFang SC, sans-serif" font-size="13" fill="#64748B">桌面研究 + 行业报告</text>

      <rect x="0" y="128" width="200" height="106" rx="14" fill="#F0FDFA" stroke="#99F6E4"/>
      <text x="16" y="158" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#0F766E">SAM 判断基准</text>
      <text x="16" y="184" font-family="PingFang SC, sans-serif" font-size="14" fill="#134E4A">&lt; 1 亿 → 可做但上限小</text>
      <text x="16" y="208" font-family="PingFang SC, sans-serif" font-size="13" fill="#0D9488">竞品营收与搜索指数</text>

      <rect x="0" y="256" width="200" height="106" rx="14" fill="#FFF7ED" stroke="#FDBA74"/>
      <text x="16" y="286" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#C2410C">SOM 判断基准</text>
      <text x="16" y="312" font-family="PingFang SC, sans-serif" font-size="14" fill="#7C2D12">&lt; 1000 万 → 难规模化</text>
      <text x="16" y="336" font-family="PingFang SC, sans-serif" font-size="13" fill="#EA580C">细分人群落地验证</text>
    </g>
  </g>

  <!-- Right: Value-Based Pricing Scale & A/B Lab Flasks -->
  <g transform="translate(796, 200)" filter="url(#cardShadow)">
    <rect width="720" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">定价实验室：价值定价与低成本 A/B 测试</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">定价太低无法覆盖获客成本（LTV &lt; CAC）；定价太高导致转化骤降</text>

    <!-- Value Pricing Box -->
    <rect x="36" y="102" width="648" height="205" rx="18" fill="#0F172A"/>
    <text x="64" y="140" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#5EEAD4">推荐策略：价值定价法（Value-Based Pricing）</text>
    <rect x="64" y="158" width="592" height="56" rx="12" fill="#1E293B" stroke="#334155"/>
    <text x="360" y="193" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#FBBF24">合理价格 ＝ 用户感知价值 × 30% ~ 40%</text>
    <text x="64" y="246" font-family="PingFang SC, sans-serif" font-size="15" fill="#CBD5E1">示例：自动整理会议纪要每月帮用户省下 900 元时间成本</text>
    <text x="64" y="274" font-family="PingFang SC, sans-serif" font-size="15" fill="#94A3B8">→ 合理定价区间 = 900 × 40% ≈ 360 元/月（覆盖 CAC 且留足利润空间）</text>

    <!-- 3 Landing Page A/B Test Flasks -->
    <text x="36" y="346" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#0F172A">Landing Page 价格实验：同一页面仅改价格，实测「价格 × 转化率 = 总收益」</text>

    <g transform="translate(36, 368)">
      <!-- Flask A -->
      <rect x="0" y="0" width="202" height="184" rx="16" fill="#F8FAFC" stroke="#CBD5E1"/>
      <text x="101" y="36" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#475569">实验组 A · ¥99</text>
      <circle cx="101" cy="86" r="30" fill="#E2E8F0"/>
      <text x="101" y="92" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#334155">4.0%</text>
      <text x="101" y="138" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" fill="#64748B">百人收益：¥396</text>
      <text x="101" y="164" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#94A3B8">薄利但 LTV 偏低</text>

      <!-- Flask B (Winner) -->
      <rect x="223" y="0" width="202" height="184" rx="16" fill="#F0FDFA" stroke="#0D9488" stroke-width="2.5"/>
      <rect x="275" y="-12" width="98" height="24" rx="12" fill="#0D9488"/>
      <text x="324" y="4" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="12" font-weight="700" fill="#FFFFFF">最优收益</text>
      <text x="324" y="36" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#0F766E">实验组 B · ¥199</text>
      <circle cx="324" cy="86" r="30" fill="#14B8A6"/>
      <text x="324" y="92" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#FFFFFF">3.2%</text>
      <text x="324" y="138" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#0F766E">百人收益：¥637</text>
      <text x="324" y="164" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#0D9488">中间档锚定效应最佳</text>

      <!-- Flask C -->
      <rect x="446" y="0" width="202" height="184" rx="16" fill="#FFF7ED" stroke="#FDBA74"/>
      <text x="547" y="36" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#C2410C">实验组 C · ¥299</text>
      <circle cx="547" cy="86" r="30" fill="#FED7AA"/>
      <text x="547" y="92" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#9A3412">1.5%</text>
      <text x="547" y="138" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" fill="#9A3412">百人收益：¥448</text>
      <text x="547" y="164" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#EA580C">转化率明显下降</text>
    </g>
  </g>
"""
    return wrap_svg(
        "Stage 02",
        "市场测试理论框架：大规模投入前先用最小成本测出真相",
        "通过 TAM/SAM/SOM 评估盘子大小，用价值定价与 Landing Page 实测最优商业参数",
        body,
    )


def svg_03_growth() -> str:
    body = """
  <!-- Left: PMF Gatekeeper (Leaking Bucket vs Magnetic Beacon) -->
  <g transform="translate(84, 200)" filter="url(#cardShadow)">
    <rect width="680" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">第一法则：没找到 PMF 前，禁止盲目烧钱推广</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">获客成本高 = 没找到 PMF / 人群错 / 渠道错 / 漏水桶效应</text>

    <!-- Leaking Bucket warning -->
    <rect x="36" y="106" width="608" height="200" rx="16" fill="#FEF2F2" stroke="#FECACA"/>
    <text x="60" y="140" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#B91C1C">✕ 没找到 PMF 就投放 = 给漏水桶灌水</text>
    <!-- Bucket illustration -->
    <g transform="translate(80, 160)">
      <path d="M 10 10 L 90 10 L 80 110 L 20 110 Z" fill="#FFFFFF" stroke="#EF4444" stroke-width="3.5"/>
      <path d="M 18 75 L 82 75 L 80 108 L 20 108 Z" fill="#FCA5A5" opacity="0.6"/>
      <!-- Water drops leaking out -->
      <circle cx="96" cy="82" r="5" fill="#EF4444"/>
      <circle cx="106" cy="96" r="4" fill="#EF4444"/>
      <circle cx="8" cy="86" r="4.5" fill="#EF4444"/>
      <text x="145" y="40" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#991B1B">次周留存 &lt; 20% · 停止推广立刻停止增长</text>
      <text x="145" y="70" font-family="PingFang SC, sans-serif" font-size="14" fill="#7F1D1D">正确动作：回到产品 → 访谈最爱你的 10 个核心用户</text>
      <text x="145" y="96" font-family="PingFang SC, sans-serif" font-size="14" fill="#7F1D1D">先把次周留存做到 &gt; 40%，再谈规模化获客</text>
    </g>

    <!-- PMF Magnetic Beacon -->
    <rect x="36" y="328" width="608" height="222" rx="16" fill="#F0FDFA" stroke="#5EEAD4" stroke-width="1.5"/>
    <text x="60" y="362" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#0F766E">✓ 找到 PMF 的核心信号：停掉广告依然有自然增长</text>
    <g transform="translate(60, 386)">
      <rect x="0" y="0" width="176" height="136" rx="14" fill="#FFFFFF" stroke="#99F6E4"/>
      <text x="88" y="48" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="30" font-weight="800" fill="#0D9488">&gt; 40%</text>
      <text x="88" y="80" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#0F172A">次周留存率</text>
      <text x="88" y="106" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#64748B">用户形成使用习惯</text>

      <rect x="192" y="0" width="176" height="136" rx="14" fill="#FFFFFF" stroke="#99F6E4"/>
      <text x="280" y="48" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="30" font-weight="800" fill="#0D9488">&gt; 50</text>
      <text x="280" y="80" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#0F172A">NPS 净推荐值</text>
      <text x="280" y="106" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#64748B">用户主动口碑传播</text>

      <rect x="384" y="0" width="176" height="136" rx="14" fill="#FFFFFF" stroke="#99F6E4"/>
      <text x="472" y="48" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="26" font-weight="800" fill="#0D9488">5% / 20%</text>
      <text x="472" y="80" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#0F172A">付费转化率</text>
      <text x="472" y="106" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#64748B">B2C ≥5% · B2B ≥20%</text>
    </g>
  </g>

  <!-- Right: Small Team 3 Principles & 4 Zero-Cost Growth Engines -->
  <g transform="translate(796, 200)" filter="url(#cardShadow)">
    <rect width="720" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">2 人小团队的增长策略：拼机制，不拼预算</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">三大原则：时间 &gt; 金钱 · 聚焦 1-2 个渠道做到极致 · 杠杆 &gt; 线性堆人力</text>

    <!-- Growth Engine Cards -->
    <g transform="translate(36, 108)">
      <rect x="0" y="0" width="314" height="172" rx="16" fill="#F8FAFC" stroke="#CBD5E1"/>
      <circle cx="40" cy="40" r="20" fill="#0D9488"/>
      <text x="40" y="46" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#FFFFFF">1</text>
      <text x="74" y="46" font-family="PingFang SC, sans-serif" font-size="19" font-weight="700" fill="#0F172A">干货内容营销</text>
      <text x="24" y="84" font-family="PingFang SC, sans-serif" font-size="14" fill="#334155">• 不写软文，输出真实解决方案</text>
      <text x="24" y="110" font-family="PingFang SC, sans-serif" font-size="14" fill="#334155">• 知乎 / 小红书 / 公众号 / B站</text>
      <text x="24" y="142" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#0D9488">见效：3-6 个月 · 长期复利流量</text>

      <rect x="334" y="0" width="314" height="172" rx="16" fill="#F8FAFC" stroke="#CBD5E1"/>
      <circle cx="374" cy="40" r="20" fill="#4F46E5"/>
      <text x="374" y="46" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#FFFFFF">2</text>
      <text x="408" y="46" font-family="PingFang SC, sans-serif" font-size="19" font-weight="700" fill="#0F172A">精准社群深耕</text>
      <text x="358" y="84" font-family="PingFang SC, sans-serif" font-size="14" fill="#334155">• 在目标人群聚集地先提供价值</text>
      <text x="358" y="110" font-family="PingFang SC, sans-serif" font-size="14" fill="#334155">• 建立专家信任后再引导试用</text>
      <text x="358" y="142" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#4F46E5">见效：1-3 个月 · 适合高客单价</text>

      <rect x="0" y="192" width="314" height="172" rx="16" fill="#F8FAFC" stroke="#CBD5E1"/>
      <circle cx="40" cy="232" r="20" fill="#EA580C"/>
      <text x="40" y="238" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#FFFFFF">3</text>
      <text x="74" y="238" font-family="PingFang SC, sans-serif" font-size="19" font-weight="700" fill="#0F172A">产品内口碑裂变</text>
      <text x="24" y="276" font-family="PingFang SC, sans-serif" font-size="14" fill="#334155">• 双向激励（老带新双方得利）</text>
      <text x="24" y="302" font-family="PingFang SC, sans-serif" font-size="14" fill="#334155">• 协作网络效应 / 成果分享海报</text>
      <text x="24" y="334" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#EA580C">前提：PMF 成立 · 边际成本趋零</text>

      <rect x="334" y="192" width="314" height="172" rx="16" fill="#F8FAFC" stroke="#CBD5E1"/>
      <circle cx="374" cy="232" r="20" fill="#D97706"/>
      <text x="374" y="238" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#FFFFFF">4</text>
      <text x="408" y="238" font-family="PingFang SC, sans-serif" font-size="19" font-weight="700" fill="#0F172A">SEO 搜索被动获客</text>
      <text x="358" y="276" font-family="PingFang SC, sans-serif" font-size="14" fill="#334155">• 围绕用户高频搜索痛点词布局</text>
      <text x="358" y="302" font-family="PingFang SC, sans-serif" font-size="14" fill="#334155">• 免费小工具矩阵吸引精准搜索</text>
      <text x="358" y="334" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#D97706">特点：前期投入，后续自动获客</text>
    </g>

    <!-- Bottom takeaway -->
    <rect x="36" y="496" width="648" height="58" rx="14" fill="#0F172A"/>
    <text x="360" y="531" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="17" font-weight="700" fill="#F8FAFC">小团队增长公式：聚焦 1 个核心渠道 × 设计自增长飞轮 = 越跑越省钱</text>
  </g>
"""
    return wrap_svg(
        "Stage 03",
        "营销获客理论框架：小团队的 PMF 阀门与自增长引擎",
        "大公司烧钱买流量，小团队用「内容、社群、裂变、SEO」构建低成本增长复利",
        body,
    )


def svg_04_ops() -> str:
    body = """
  <!-- Top: AARRR Multiplicative Funnel Machine -->
  <g transform="translate(84, 198)" filter="url(#cardShadow)">
    <rect width="1432" height="290" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="46" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">运营增长的乘法效应：AARRR 全链路系统</text>
    <text x="36" y="74" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">运营 ≠ 打杂或只管拉新，而是连接产品与用户，系统性撬动 5 个乘数环节</text>

    <!-- 5 connected funnel stages -->
    <g transform="translate(36, 100)">
      <rect x="0" y="0" width="236" height="104" rx="16" fill="#EFF6FF" stroke="#93C5FD" stroke-width="2"/>
      <text x="118" y="34" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" font-weight="700" fill="#1D4ED8">A · Acquisition</text>
      <text x="118" y="64" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">获客</text>
      <text x="118" y="88" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#475569">让更多精准人知道</text>

      <text x="257" y="60" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="24" font-weight="800" fill="#0D9488">×</text>

      <rect x="278" y="0" width="236" height="104" rx="16" fill="#F0FDFA" stroke="#5EEAD4" stroke-width="2"/>
      <text x="396" y="34" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" font-weight="700" fill="#0F766E">A · Activation</text>
      <text x="396" y="64" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">激活率</text>
      <text x="396" y="88" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#475569">引导体验 Aha 时刻</text>

      <text x="535" y="60" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="24" font-weight="800" fill="#0D9488">×</text>

      <rect x="556" y="0" width="236" height="104" rx="16" fill="#EEF2FF" stroke="#A5B4FC" stroke-width="2"/>
      <text x="674" y="34" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" font-weight="700" fill="#4338CA">R · Retention</text>
      <text x="674" y="64" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">留存率</text>
      <text x="674" y="88" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#475569">养成习惯持续使用</text>

      <text x="813" y="60" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="24" font-weight="800" fill="#0D9488">×</text>

      <rect x="834" y="0" width="236" height="104" rx="16" fill="#FFFBEB" stroke="#FCD34D" stroke-width="2"/>
      <text x="952" y="34" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" font-weight="700" fill="#B45309">R · Revenue</text>
      <text x="952" y="64" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">变现率</text>
      <text x="952" y="88" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#475569">提升 LTV 与复购</text>

      <text x="1091" y="60" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="24" font-weight="800" fill="#0D9488">×</text>

      <rect x="1112" y="0" width="248" height="104" rx="16" fill="#FFF7ED" stroke="#FDBA74" stroke-width="2"/>
      <text x="1236" y="34" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="14" font-weight="700" fill="#C2410C">R · Referral</text>
      <text x="1236" y="64" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">推荐率</text>
      <text x="1236" y="88" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#475569">老用户带来新用户</text>
    </g>

    <!-- Compound math bar -->
    <rect x="36" y="220" width="1360" height="48" rx="12" fill="#0F172A"/>
    <text x="716" y="250" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#F8FAFC">复利效应：每个环节只需优化 +10% → 整体增长 = 1.1⁵ = 1.61（总产出提升 +61%！）</text>
  </g>

  <!-- Bottom 3 Principles -->
  <g transform="translate(84, 512)">
    <g filter="url(#cardShadow)">
      <rect x="0" y="0" width="458" height="275" rx="20" fill="#FFFFFF" stroke="#E2E8F0"/>
      <rect x="0" y="0" width="458" height="8" rx="4" fill="url(#tealGrad)"/>
      <text x="30" y="48" font-family="PingFang SC, sans-serif" font-size="20" font-weight="700" fill="#0F766E">原则 1：自动化 &gt; 人工重复</text>
      <text x="30" y="82" font-family="PingFang SC, sans-serif" font-size="15" fill="#334155">• 高频重复工作优先自动化（欢迎流、日报）</text>
      <text x="30" y="114" font-family="PingFang SC, sans-serif" font-size="15" fill="#334155">• 中频重要工作半自动（工具 + 人工介入）</text>
      <text x="30" y="146" font-family="PingFang SC, sans-serif" font-size="15" fill="#334155">• 低频需要创意的活动才保持纯人工</text>
      <rect x="30" y="180" width="398" height="66" rx="12" fill="#F0FDFA"/>
      <text x="229" y="210" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#0F766E">24 小时稳定运行，服务 1000 人与 1 万人成本趋同</text>
      <text x="229" y="232" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#0D9488">做一次自动化配置，长期复用 N 次</text>
    </g>

    <g transform="translate(487, 0)" filter="url(#cardShadow)">
      <rect x="0" y="0" width="458" height="275" rx="20" fill="#FFFFFF" stroke="#E2E8F0"/>
      <rect x="0" y="0" width="458" height="8" rx="4" fill="url(#indigoGrad)"/>
      <text x="30" y="48" font-family="PingFang SC, sans-serif" font-size="20" font-weight="700" fill="#4338CA">原则 2：流程化 &gt; 随机应变</text>
      <text x="30" y="82" font-family="PingFang SC, sans-serif" font-size="15" fill="#334155">• Level 1：把步骤写成 SOP 文档</text>
      <text x="30" y="114" font-family="PingFang SC, sans-serif" font-size="15" fill="#334155">• Level 2：把流程固化进协同工具</text>
      <text x="30" y="146" font-family="PingFang SC, sans-serif" font-size="15" fill="#334155">• Level 3：机器按触发条件自动流转</text>
      <rect x="30" y="180" width="398" height="66" rx="12" fill="#EEF2FF"/>
      <text x="229" y="210" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#4338CA">新人看文档即可上手，质量不依赖个人状态</text>
      <text x="229" y="232" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#4F46E5">Day 0 → Day 1 → Day 3 → Day 7 自动化激活链</text>
    </g>

    <g transform="translate(974, 0)" filter="url(#cardShadow)">
      <rect x="0" y="0" width="458" height="275" rx="20" fill="#FFFFFF" stroke="#E2E8F0"/>
      <rect x="0" y="0" width="458" height="8" rx="4" fill="url(#orangeGrad)"/>
      <text x="30" y="48" font-family="PingFang SC, sans-serif" font-size="20" font-weight="700" fill="#C2410C">原则 3：数据驱动 &gt; 拍脑袋</text>
      <text x="30" y="82" font-family="PingFang SC, sans-serif" font-size="15" fill="#334155">• 每天/每周追踪核心转化漏斗</text>
      <text x="30" y="114" font-family="PingFang SC, sans-serif" font-size="15" fill="#334155">• 精确定位是哪个环节掉队（瓶颈）</text>
      <text x="30" y="146" font-family="PingFang SC, sans-serif" font-size="15" fill="#334155">• 用 A/B 实验代替争论，持续调优</text>
      <rect x="30" y="180" width="398" height="66" rx="12" fill="#FFF7ED"/>
      <text x="229" y="210" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#C2410C">只有可测量，才能被稳定优化与复制</text>
      <text x="229" y="232" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" fill="#EA580C">先找到漏斗最窄的一环，集中火力突破</text>
    </g>
  </g>
"""
    return wrap_svg(
        "Stage 04",
        "运营体系理论框架：2 人团队如何搭出可扩展的增长机器",
        "用自动化、SOP 流程化与数据驱动，把一次性的劳动变成全天候复利系统",
        body,
    )


def svg_05_toolbox() -> str:
    body = """
  <!-- Left: PMF 12-Point Gauge & Sean Ellis 40% Rule -->
  <g transform="translate(84, 200)" filter="url(#cardShadow)">
    <rect width="690" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">仪表盘 1：PMF 季度体检雷达（满分 12 项）</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">定量指标 + Sean Ellis 测试 + 定性用户信号，拒绝自我感觉良好</text>

    <!-- Semicircle gauge visual -->
    <g transform="translate(345, 275)">
      <path d="M -160 0 A 160 160 0 0 1 -55 -150" fill="none" stroke="#EF4444" stroke-width="26" stroke-linecap="round"/>
      <path d="M -42 -154 A 160 160 0 0 1 65 -146" fill="none" stroke="#F59E0B" stroke-width="26" stroke-linecap="round"/>
      <path d="M 78 -140 A 160 160 0 0 1 160 0" fill="none" stroke="#10B981" stroke-width="26" stroke-linecap="round"/>
      <!-- Needle pointing to green without crossing center text -->
      <line x1="0" y1="0" x2="112" y2="-88" stroke="#0F172A" stroke-width="6" stroke-linecap="round"/>
      <circle cx="0" cy="0" r="14" fill="#0F172A"/>
      <rect x="-78" y="-114" width="156" height="62" rx="14" fill="#F0FDFA" stroke="#5EEAD4" stroke-width="1.5"/>
      <text x="0" y="-82" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="25" font-weight="800" fill="#0F766E">≥ 9 / 12</text>
      <text x="0" y="-60" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#0D9488">找到 PMF 达标线</text>
      <text x="-155" y="34" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#DC2626">&lt;6 项：未达标</text>
      <text x="0" y="34" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#D97706">6-8 项：接近 PMF</text>
      <text x="155" y="34" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="13" font-weight="700" fill="#059669">≥9 项：可扩张</text>
    </g>

    <!-- Sean Ellis Test box -->
    <rect x="36" y="348" width="618" height="202" rx="16" fill="#F8FAFC" stroke="#CBD5E1"/>
    <text x="60" y="384" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#0F172A">Sean Ellis 黄金一问：「如果明天产品关闭，你会怎样？」</text>
    <g transform="translate(60, 408)">
      <text x="0" y="20" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#0F766E">非常失望</text>
      <rect x="92" y="4" width="330" height="24" rx="8" fill="#E2E8F0"/>
      <rect x="92" y="4" width="180" height="24" rx="8" fill="url(#tealGrad)"/>
      <text x="436" y="21" font-family="PingFang SC, sans-serif" font-size="15" font-weight="700" fill="#0D9488">≥ 40% 即过关</text>

      <text x="0" y="62" font-family="PingFang SC, sans-serif" font-size="15" fill="#475569">有点失望</text>
      <rect x="92" y="46" width="330" height="22" rx="8" fill="#E2E8F0"/>
      <rect x="92" y="46" width="115" height="22" rx="8" fill="#94A3B8"/>

      <text x="0" y="102" font-family="PingFang SC, sans-serif" font-size="15" fill="#475569">无所谓</text>
      <rect x="92" y="86" width="330" height="22" rx="8" fill="#E2E8F0"/>
      <rect x="92" y="86" width="65" height="22" rx="8" fill="#CBD5E1"/>
    </g>
  </g>

  <!-- Right: Pivot Decision Radar (4 Signals) -->
  <g transform="translate(806, 200)" filter="url(#cardShadow)">
    <rect width="710" height="585" rx="22" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="36" y="48" font-family="PingFang SC, sans-serif" font-size="22" font-weight="700" fill="#0F172A">仪表盘 2：转向决策信号灯（4 维扫描）</text>
    <text x="36" y="76" font-family="PingFang SC, sans-serif" font-size="15" fill="#64748B">当核心指标连续 3 个月不达标，立即用 4 个客观信号决定是否转向（Pivot）</text>

    <g transform="translate(36, 108)">
      <rect x="0" y="0" width="308" height="156" rx="16" fill="#FFF7ED" stroke="#FDBA74"/>
      <text x="22" y="36" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#C2410C">信号 1 · 用户真实反馈</text>
      <text x="22" y="68" font-family="PingFang SC, sans-serif" font-size="14" fill="#7C2D12">• 嘴上说不错但实际不用</text>
      <text x="22" y="96" font-family="PingFang SC, sans-serif" font-size="14" fill="#7C2D12">• 实际用法和设想完全不同</text>
      <text x="22" y="124" font-family="PingFang SC, sans-serif" font-size="14" fill="#7C2D12">• 说需要但坚决不肯付费</text>

      <rect x="330" y="0" width="308" height="156" rx="16" fill="#FEF2F2" stroke="#FCA5A5"/>
      <text x="352" y="36" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#B91C1C">信号 2 · 数据趋势预警</text>
      <text x="352" y="68" font-family="PingFang SC, sans-serif" font-size="14" fill="#7F1D1D">• 连续 3 个月指标停滞或下滑</text>
      <text x="352" y="96" font-family="PingFang SC, sans-serif" font-size="14" fill="#7F1D1D">• 多次优化仍无显著改善</text>
      <text x="352" y="124" font-family="PingFang SC, sans-serif" font-size="14" fill="#7F1D1D">• CAC 上升且 LTV / CAC &lt; 2</text>

      <rect x="0" y="176" width="308" height="156" rx="16" fill="#EEF2FF" stroke="#A5B4FC"/>
      <text x="22" y="212" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#4338CA">信号 3 · 外部市场变化</text>
      <text x="22" y="244" font-family="PingFang SC, sans-serif" font-size="14" fill="#312E81">• 竞品推出压倒性更好方案</text>
      <text x="22" y="272" font-family="PingFang SC, sans-serif" font-size="14" fill="#312E81">• 目标市场需求明显萎缩</text>
      <text x="22" y="300" font-family="PingFang SC, sans-serif" font-size="14" fill="#312E81">• 底层技术或政策窗口切换</text>

      <rect x="330" y="176" width="308" height="156" rx="16" fill="#FFFBEB" stroke="#FCD34D"/>
      <text x="352" y="212" font-family="PingFang SC, sans-serif" font-size="18" font-weight="700" fill="#B45309">信号 4 · 团队与跑道</text>
      <text x="352" y="244" font-family="PingFang SC, sans-serif" font-size="14" fill="#78350F">• 团队长期陷入消耗看不到希望</text>
      <text x="352" y="272" font-family="PingFang SC, sans-serif" font-size="14" fill="#78350F">• 现金流跑道不足 6 个月</text>
      <text x="352" y="300" font-family="PingFang SC, sans-serif" font-size="14" fill="#78350F">• 需要果断止损保留火种</text>
    </g>

    <!-- Final Decision Matrix -->
    <g transform="translate(36, 462)">
      <rect width="638" height="90" rx="14" fill="#0F172A"/>
      <text x="28" y="32" font-family="PingFang SC, sans-serif" font-size="16" font-weight="700" fill="#5EEAD4">转向裁决标准（达标信号数）：</text>
      <text x="28" y="58" font-family="PingFang SC, sans-serif" font-size="14" fill="#F8FAFC">≥ 3 个 → 强烈建议转向（从 10 种类型中选 1-2 个）</text>
      <text x="28" y="79" font-family="PingFang SC, sans-serif" font-size="14" fill="#CBD5E1">2 个 → 预警评估   |   &lt; 2 个 → 继续优化核心体验，暂不转向</text>
    </g>
  </g>
"""
    return wrap_svg(
        "实战工具箱",
        "核心决策模板：用量化检查清单告别拍脑袋",
        "内含 PMF 12 项体检、Sean Ellis 测试与 4 维转向决策矩阵，填空即用",
        body,
    )


ILLUSTRATIONS = [
    ("00-readme-roadmap", svg_00_readme),
    ("00-asset-light-essence", svg_00_asset_light),
    ("00-lean-startup-cycle", svg_00_lean_startup),
    ("01-demand-validation", svg_01_demand),
    ("02-market-testing", svg_02_market),
    ("03-growth-marketing", svg_03_growth),
    ("04-operations-system", svg_04_ops),
    ("05-decision-toolbox", svg_05_toolbox),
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
