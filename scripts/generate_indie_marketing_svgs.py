#!/usr/bin/env python3
"""Generate 12 editorial-grade pure SVG vector illustrations for kbs/indie-marketing/."""

from pathlib import Path
import xml.etree.ElementTree as ET

OUT_DIR = Path(__file__).resolve().parent.parent / "kbs" / "indie-marketing" / "assets" / "images"
OUT_DIR.mkdir(parents=True, exist_ok=True)

STYLE = """<style>
    text { font-family: "PingFang SC", "Hiragino Sans GB", "Noto Sans SC", "Microsoft YaHei", -apple-system, BlinkMacSystemFont, sans-serif; }
  </style>"""

SVGS = {}

# 00: Cover & Global Roadmap (exact 16:9 -> 1120x630)
SVGS["00-indie-marketing-roadmap.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 630" width="1120" height="630">
  {STYLE}
  <defs>
    <linearGradient id="heroBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="55%" stop-color="#1E293B"/>
      <stop offset="100%" stop-color="#1E1B4B"/>
    </linearGradient>
    <linearGradient id="accentBar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="50%" stop-color="#818CF8"/>
      <stop offset="100%" stop-color="#34D399"/>
    </linearGradient>
  </defs>

  <!-- Full 16:9 Canvas -->
  <rect width="1120" height="630" fill="url(#heroBg)"/>
  <!-- Subtle decorative circles -->
  <circle cx="1020" cy="95" r="150" fill="#38BDF8" fill-opacity="0.06"/>
  <circle cx="110" cy="560" r="170" fill="#818CF8" fill-opacity="0.07"/>
  <rect x="0" y="0" width="1120" height="6" fill="url(#accentBar)"/>

  <!-- Header Badge & Title -->
  <rect x="56" y="42" width="340" height="32" rx="16" fill="#1E3A8A" stroke="#38BDF8" stroke-width="1"/>
  <text x="226" y="63" text-anchor="middle" font-size="13.5" font-weight="700" fill="#7DD3FC">INDIE PRODUCT MARKETING · 100 真实热问</text>

  <text x="56" y="122" font-size="36" font-weight="800" fill="#F8FAFC">独立产品营销实战作战地图</text>
  <text x="56" y="156" font-size="16" fill="#CBD5E1">AI 已经让“写文案、出素材”趋近零成本，真正决定生死的卡点在：前置情报黑盒 → 冷启动破零 → 复利分发 → 透明变现</text>

  <!-- 4 Stage Cards -->
  <!-- Stage 1 -->
  <rect x="56" y="192" width="236" height="315" rx="16" fill="#FFFFFF" fill-opacity="0.06" stroke="#38BDF8" stroke-width="1.8"/>
  <rect x="74" y="210" width="142" height="26" rx="6" fill="#0284C7"/>
  <text x="145" y="228" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">STAGE 01 · 前置情报</text>
  <text x="74" y="264" font-size="18" font-weight="700" fill="#F8FAFC">看穿战场真相</text>
  <text x="74" y="292" font-size="12.5" fill="#94A3B8">模块一至四 · Q001–Q040</text>
  <line x1="74" y1="308" x2="274" y2="308" stroke="#334155" stroke-width="1"/>
  <text x="74" y="336" font-size="13.5" fill="#E2E8F0">• 拆穿竞品真实流量与暗流</text>
  <text x="74" y="366" font-size="13.5" fill="#E2E8F0">• 广告库筛 >30 天赚钱素材</text>
  <text x="74" y="396" font-size="13.5" fill="#E2E8F0">• 挖 Reddit 与 1–3 星差评</text>
  <text x="74" y="426" font-size="13.5" fill="#E2E8F0">• 严防视角与幸存者偏差</text>
  <rect x="74" y="454" width="200" height="34" rx="8" fill="#0C4A6E"/>
  <text x="174" y="476" text-anchor="middle" font-size="12" font-weight="700" fill="#7DD3FC">核心产出：48h 一页情报卡</text>

  <!-- Arrow 1->2 -->
  <line x1="294" y1="350" x2="316" y2="350" stroke="#38BDF8" stroke-width="2.5"/>
  <polygon points="322,350 313,344 313,356" fill="#38BDF8"/>

  <!-- Stage 2 -->
  <rect x="324" y="192" width="236" height="315" rx="16" fill="#FFFFFF" fill-opacity="0.06" stroke="#818CF8" stroke-width="1.8"/>
  <rect x="342" y="210" width="136" height="26" rx="6" fill="#4F46E5"/>
  <text x="410" y="228" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">STAGE 02 · 冷启动</text>
  <text x="342" y="264" font-size="18" font-weight="700" fill="#F8FAFC">破零前 100 单</text>
  <text x="342" y="292" font-size="12.5" fill="#94A3B8">模块五 · Q041–Q050</text>
  <line x1="342" y1="308" x2="542" y2="308" stroke="#334155" stroke-width="1"/>
  <text x="342" y="336" font-size="13.5" fill="#E2E8F0">• 14 天强行破零执行清单</text>
  <text x="342" y="366" font-size="13.5" fill="#E2E8F0">• Feedback-First 求吐槽破冰</text>
  <text x="342" y="396" font-size="13.5" fill="#E2E8F0">• 免登免费微工具吸粉钩子</text>
  <text x="342" y="426" font-size="13.5" fill="#E2E8F0">• 精准冷私信与首批真证言</text>
  <rect x="342" y="454" width="200" height="34" rx="8" fill="#312E81"/>
  <text x="442" y="476" text-anchor="middle" font-size="12" font-weight="700" fill="#C7D2FE">核心产出：陌生人真实付钱</text>

  <!-- Arrow 2->3 -->
  <line x1="562" y1="350" x2="584" y2="350" stroke="#818CF8" stroke-width="2.5"/>
  <polygon points="590,350 581,344 581,356" fill="#818CF8"/>

  <!-- Stage 3 -->
  <rect x="592" y="192" width="236" height="315" rx="16" fill="#FFFFFF" fill-opacity="0.06" stroke="#34D399" stroke-width="1.8"/>
  <rect x="610" y="210" width="146" height="26" rx="6" fill="#059669"/>
  <text x="683" y="228" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">STAGE 03 · 复利放量</text>
  <text x="610" y="264" font-size="18" font-weight="700" fill="#F8FAFC">UGC · 造词 · GEO</text>
  <text x="610" y="292" font-size="12.5" fill="#94A3B8">模块六至七 · Q051–Q070</text>
  <line x1="610" y1="308" x2="810" y2="308" stroke="#334155" stroke-width="1"/>
  <text x="610" y="336" font-size="13.5" fill="#E2E8F0">• 3 秒视觉钩子 + 素人矩阵</text>
  <text x="610" y="366" font-size="13.5" fill="#E2E8F0">• 成品即广告与白名单投流</text>
  <text x="610" y="396" font-size="13.5" fill="#E2E8F0">• 反向 SEO 造词与跟风追词</text>
  <text x="610" y="426" font-size="13.5" fill="#E2E8F0">• 竞品拦截页与 AI 搜索 GEO</text>
  <rect x="610" y="454" width="200" height="34" rx="8" fill="#064E3B"/>
  <text x="710" y="476" text-anchor="middle" font-size="12" font-weight="700" fill="#6EE7B7">核心产出：稳定增长主引擎</text>

  <!-- Arrow 3->4 -->
  <line x1="830" y1="350" x2="852" y2="350" stroke="#34D399" stroke-width="2.5"/>
  <polygon points="858,350 849,344 849,356" fill="#34D399"/>

  <!-- Stage 4 -->
  <rect x="860" y="192" width="204" height="315" rx="16" fill="#FFFFFF" fill-opacity="0.06" stroke="#F59E0B" stroke-width="1.8"/>
  <rect x="876" y="210" width="152" height="26" rx="6" fill="#D97706"/>
  <text x="952" y="228" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">STAGE 04 · 变现与案例</text>
  <text x="876" y="264" font-size="18" font-weight="700" fill="#F8FAFC">转化 · 归因 · 标杆</text>
  <text x="876" y="292" font-size="12.5" fill="#94A3B8">模块八至十 · Q071–Q100</text>
  <line x1="876" y1="308" x2="1048" y2="308" stroke="#334155" stroke-width="1"/>
  <text x="876" y="336" font-size="13.5" fill="#E2E8F0">• 漏斗排错与透明定价</text>
  <text x="876" y="366" font-size="13.5" fill="#E2E8F0">• B2C → B2B 客单跃迁</text>
  <text x="876" y="396" font-size="13.5" fill="#E2E8F0">• AI 流水线与 LTV 算账</text>
  <text x="876" y="426" font-size="13.5" fill="#E2E8F0">• Higgsfield 等 10 案例</text>
  <rect x="876" y="454" width="172" height="34" rx="8" fill="#78350F"/>
  <text x="962" y="476" text-anchor="middle" font-size="12" font-weight="700" fill="#FDE68A">核心原则：证据与边界分离</text>

  <!-- Bottom Discipline Strip -->
  <rect x="56" y="538" width="1008" height="54" rx="12" fill="#0F172A" stroke="#334155" stroke-width="1.2"/>
  <text x="560" y="570" text-anchor="middle" font-size="14" font-weight="600" fill="#E2E8F0">全库方法论铁律：AI 是前置情报之后的放大器 ｜ 任何案例拆解严格做到「已验证路径 · 成立边界 · 证据缺口」三分离</text>
</svg>'''

# 01: AI Era Marketing Bottleneck Shift
SVGS["01-ai-era-bottleneck.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 470" width="1000" height="470">
  {STYLE}
  <rect width="1000" height="470" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 01：ChatGPT for Marketing 之后，独立产品营销的真实瓶颈转移</text>

  <!-- Left: Commoditized -->
  <rect x="30" y="64" width="420" height="248" rx="14" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="2"/>
  <rect x="50" y="82" width="230" height="28" rx="7" fill="#64748B"/>
  <text x="165" y="101" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">正在快速贬值（AI 已秒级量产）</text>
  <text x="52" y="138" font-size="13.5" fill="#475569">• 凭空写 30 页营销方案与品牌口号</text>
  <text x="52" y="168" font-size="13.5" fill="#475569">• 批量生成中规中矩的广告文案与冷邮件</text>
  <text x="52" y="198" font-size="13.5" fill="#475569">• 堆砌通用行业科普 SEO 博客</text>
  <text x="52" y="228" font-size="13.5" fill="#475569">• 拍脑袋做功能清单式官网首页</text>
  <rect x="50" y="254" width="380" height="40" rx="8" fill="#FEE2E2"/>
  <text x="240" y="279" text-anchor="middle" font-size="12.5" font-weight="700" fill="#991B1B">⚠ 输入拍脑袋假设 → AI 只会 10 倍速生产精致废话</text>

  <!-- Center Arrow -->
  <line x1="452" y1="188" x2="518" y2="188" stroke="#2563EB" stroke-width="3"/>
  <polygon points="528,188 514,180 514,196" fill="#2563EB"/>
  <text x="488" y="172" text-anchor="middle" font-size="12" font-weight="700" fill="#1D4ED8">稀缺壁垒</text>
  <text x="488" y="210" text-anchor="middle" font-size="12" font-weight="700" fill="#1D4ED8">前移</text>

  <!-- Right: Scarce Moat -->
  <rect x="530" y="64" width="440" height="248" rx="14" fill="#EFF6FF" stroke="#2563EB" stroke-width="2.2"/>
  <rect x="550" y="82" width="250" height="28" rx="7" fill="#2563EB"/>
  <text x="675" y="101" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">真正稀缺的 4 大核心竞争力</text>
  <text x="552" y="138" font-size="13.5" font-weight="700" fill="#1E3A8A">1. 前置情报力：看穿同行流量盘子与赚钱长跑广告</text>
  <text x="552" y="168" font-size="13.5" font-weight="700" fill="#1E3A8A">2. 原话洞察力：从 Reddit 与 1–3 星差评抓真实买单词</text>
  <text x="552" y="198" font-size="13.5" font-weight="700" fill="#1E3A8A">3. 分发嵌入力：3 秒奇观演示、微工具、水印与造词占位</text>
  <text x="552" y="228" font-size="13.5" font-weight="700" fill="#1E3A8A">4. 信任与复利：真实人设、开源背书与 AI 搜索 GEO 权重</text>
  <rect x="550" y="254" width="400" height="40" rx="8" fill="#DCFCE7"/>
  <text x="750" y="279" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065F46">✓ 先喂一手真实情报，再让 AI 10 倍放大执行效率</text>

  <!-- Bottom: Correct 4-step sequence -->
  <rect x="30" y="334" width="940" height="110" rx="14" fill="#0F172A"/>
  <text x="55" y="362" font-size="13.5" font-weight="700" fill="#38BDF8">独立产品营销正确先后顺序（Q004）：</text>
  <rect x="55" y="378" width="205" height="48" rx="8" fill="#1E293B" stroke="#38BDF8" stroke-width="1.2"/>
  <text x="157" y="400" text-anchor="middle" font-size="12.5" font-weight="700" fill="#F8FAFC">① 48h 前置情报卡</text>
  <text x="157" y="418" text-anchor="middle" font-size="11" fill="#94A3B8">拆 3 同行 + 3 广告 + 30 差评</text>

  <line x1="262" y1="402" x2="282" y2="402" stroke="#64748B" stroke-width="2"/>
  <polygon points="288,402 280,397 280,407" fill="#64748B"/>

  <rect x="290" y="378" width="205" height="48" rx="8" fill="#1E293B" stroke="#818CF8" stroke-width="1.2"/>
  <text x="392" y="400" text-anchor="middle" font-size="12.5" font-weight="700" fill="#F8FAFC">② 手动破零 10–30 单</text>
  <text x="392" y="418" text-anchor="middle" font-size="11" fill="#94A3B8">验证陌生人真肯掏钱</text>

  <line x1="497" y1="402" x2="517" y2="402" stroke="#64748B" stroke-width="2"/>
  <polygon points="523,402 515,397 515,407" fill="#64748B"/>

  <rect x="525" y="378" width="205" height="48" rx="8" fill="#1E293B" stroke="#34D399" stroke-width="1.2"/>
  <text x="627" y="400" text-anchor="middle" font-size="12.5" font-weight="700" fill="#F8FAFC">③ 死磕 1 条主渠道</text>
  <text x="627" y="418" text-anchor="middle" font-size="11" fill="#94A3B8">短视频 UGC 或拦截 SEO/微工具</text>

  <line x1="732" y1="402" x2="752" y2="402" stroke="#64748B" stroke-width="2"/>
  <polygon points="758,402 750,397 750,407" fill="#64748B"/>

  <rect x="760" y="378" width="185" height="48" rx="8" fill="#1E293B" stroke="#F59E0B" stroke-width="1.2"/>
  <text x="852" y="400" text-anchor="middle" font-size="12.5" font-weight="700" fill="#F8FAFC">④ 投流 / pSEO / 自动化</text>
  <text x="852" y="418" text-anchor="middle" font-size="11" fill="#94A3B8">月入稳破 $3k 后放大复利</text>
</svg>'''

# 02: Competitor Traffic 5-Step Pipeline & Direct Dark Traffic Decoder
SVGS["02-competitor-traffic-pipeline.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 480" width="1000" height="480">
  {STYLE}
  <rect width="1000" height="480" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 02：竞品流量 5 步拆解流水线与破解 60% Direct“暗流量”</text>

  <!-- Top: 5-step pipeline -->
  <rect x="25" y="64" width="174" height="162" rx="12" fill="#EFF6FF" stroke="#2563EB" stroke-width="1.8"/>
  <rect x="39" y="78" width="146" height="24" rx="6" fill="#2563EB"/>
  <text x="112" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">Step 1 · 定盘子</text>
  <text x="112" y="124" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1E3A8A">Similarweb 插件</text>
  <text x="112" y="148" text-anchor="middle" font-size="11.5" fill="#475569">看月流量趋势与国家</text>
  <text x="112" y="170" text-anchor="middle" font-size="11.5" fill="#475569">Wayback 查历史转型</text>
  <text x="112" y="204" text-anchor="middle" font-size="11" fill="#2563EB">过滤脉冲 vs 常青曲线</text>

  <line x1="199" y1="145" x2="216" y2="145" stroke="#64748B" stroke-width="2"/>
  <polygon points="222,145 214,140 214,150" fill="#64748B"/>

  <rect x="223" y="64" width="174" height="162" rx="12" fill="#EEF2FF" stroke="#4F46E5" stroke-width="1.8"/>
  <rect x="237" y="78" width="146" height="24" rx="6" fill="#4F46E5"/>
  <text x="310" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">Step 2 · 扒结构</text>
  <text x="310" y="124" text-anchor="middle" font-size="12.5" font-weight="700" fill="#312E81">sitemap.xml + site:</text>
  <text x="310" y="148" text-anchor="middle" font-size="11.5" fill="#475569">看清全站目录家底</text>
  <text x="310" y="170" text-anchor="middle" font-size="11.5" fill="#475569">/tools /vs /motion</text>
  <text x="310" y="204" text-anchor="middle" font-size="11" fill="#4F46E5">定位 Top 20 引流页</text>

  <line x1="397" y1="145" x2="414" y2="145" stroke="#64748B" stroke-width="2"/>
  <polygon points="420,145 412,140 412,150" fill="#64748B"/>

  <rect x="421" y="64" width="174" height="162" rx="12" fill="#ECFDF5" stroke="#059669" stroke-width="1.8"/>
  <rect x="435" y="78" width="146" height="24" rx="6" fill="#059669"/>
  <text x="508" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">Step 3 · 辨词源</text>
  <text x="508" y="124" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065F46">Ahrefs / Semrush</text>
  <text x="508" y="148" text-anchor="middle" font-size="11.5" fill="#475569">非品牌词高 = SEO 驱动</text>
  <text x="508" y="170" text-anchor="middle" font-size="11.5" fill="#475569">纯品牌词高 = 社媒种草</text>
  <text x="508" y="204" text-anchor="middle" font-size="11" fill="#059669">区分拉式 vs 推式流量</text>

  <line x1="595" y1="145" x2="612" y2="145" stroke="#64748B" stroke-width="2"/>
  <polygon points="618,145 610,140 610,150" fill="#64748B"/>

  <rect x="619" y="64" width="174" height="162" rx="12" fill="#FFFBEB" stroke="#D97706" stroke-width="1.8"/>
  <rect x="633" y="78" width="146" height="24" rx="6" fill="#D97706"/>
  <text x="706" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">Step 4 · 抄渠道库</text>
  <text x="706" y="124" text-anchor="middle" font-size="12.5" font-weight="700" fill="#92400E">外链与引荐域名</text>
  <text x="706" y="148" text-anchor="middle" font-size="11.5" fill="#475569">导航站 / Best 盘点文</text>
  <text x="706" y="170" text-anchor="middle" font-size="11.5" fill="#475569">YouTube 测评与 ?via=</text>
  <text x="706" y="204" text-anchor="middle" font-size="11" fill="#B45309">复刻同行的合作通讯录</text>

  <line x1="793" y1="145" x2="810" y2="145" stroke="#64748B" stroke-width="2"/>
  <polygon points="816,145 808,140 808,150" fill="#64748B"/>

  <rect x="817" y="64" width="158" height="162" rx="12" fill="#FFF1F2" stroke="#E11D48" stroke-width="1.8"/>
  <rect x="830" y="78" width="132" height="24" rx="6" fill="#E11D48"/>
  <text x="896" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">Step 5 · 划边界</text>
  <text x="896" y="124" text-anchor="middle" font-size="12.5" font-weight="700" fill="#9F1239">反偏差核验</text>
  <text x="896" y="148" text-anchor="middle" font-size="11.5" fill="#475569">警惕视角偏差</text>
  <text x="896" y="170" text-anchor="middle" font-size="11.5" fill="#475569">追问失败冷词样本</text>
  <text x="896" y="204" text-anchor="middle" font-size="11" font-weight="700" fill="#E11D48">单列“证据缺口”</text>

  <!-- Bottom: Cracking Direct 60% Dark Traffic -->
  <rect x="25" y="250" width="950" height="205" rx="14" fill="#F8FAFC" stroke="#334155" stroke-width="1.8"/>
  <rect x="45" y="266" width="380" height="28" rx="7" fill="#1E293B"/>
  <text x="235" y="285" text-anchor="middle" font-size="13" font-weight="700" fill="#F8FAFC">拆解黑箱：为什么爆款 AI 站 Direct 常高达 60%？（Q012）</text>

  <rect x="45" y="310" width="215" height="126" rx="10" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.5"/>
  <text x="152" y="335" text-anchor="middle" font-size="13" font-weight="700" fill="#1E40AF">1. 短视频视觉种草</text>
  <text x="60" y="362" font-size="11.5" fill="#475569">TikTok/Reels 看完演示后</text>
  <text x="60" y="382" font-size="11.5" fill="#475569">用户自己切浏览器搜域名</text>
  <text x="60" y="416" font-size="11.5" font-weight="700" fill="#2563EB">查法：搜 TikTok/YT 品牌词</text>

  <rect x="276" y="310" width="215" height="126" rx="10" fill="#FFFFFF" stroke="#C4B5FD" stroke-width="1.5"/>
  <text x="383" y="335" text-anchor="middle" font-size="13" font-weight="700" fill="#5B21B6">2. 社群与通讯暗流</text>
  <text x="291" y="362" font-size="11.5" fill="#475569">微信/Discord/Slack/邮件</text>
  <text x="291" y="382" font-size="11.5" fill="#475569">转发链接丢失 Referrer</text>
  <text x="291" y="416" font-size="11.5" font-weight="700" fill="#7C3AED">查法：搜 X 与 Substack 提及</text>

  <rect x="507" y="310" width="215" height="126" rx="10" fill="#FFFFFF" stroke="#6EE7B7" stroke-width="1.5"/>
  <text x="614" y="335" text-anchor="middle" font-size="13" font-weight="700" fill="#065F46">3. 高复购老用户回访</text>
  <text x="522" y="362" font-size="11.5" fill="#475569">老用户直接敲网址或书签</text>
  <text x="522" y="382" font-size="11.5" fill="#475569">天天打开干活（好生意！）</text>
  <text x="522" y="416" font-size="11.5" font-weight="700" fill="#059669">查法：看停留时长 &gt; 5 分钟</text>

  <rect x="738" y="310" width="217" height="126" rx="10" fill="#FFFFFF" stroke="#FCD34D" stroke-width="1.5"/>
  <text x="846" y="335" text-anchor="middle" font-size="13" font-weight="700" fill="#92400E">4. 客户端跳网页支付</text>
  <text x="753" y="362" font-size="11.5" fill="#475569">桌面端/插件/App 计费与</text>
  <text x="753" y="382" font-size="11.5" fill="#475569">登录跳回浏览器也会算直访</text>
  <text x="753" y="416" font-size="11.5" font-weight="700" fill="#D97706">查法：小号实测完整路径</text>
</svg>'''

# 03: Competitor Ad Spy Funnel & Small-Budget Testing
SVGS["03-ad-spy-funnel.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 470" width="1000" height="470">
  {STYLE}
  <rect width="1000" height="470" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 03：竞品广告透视漏斗（筛真赚钱素材）与 $30/天最小测试架构</text>

  <!-- Left: Spy Funnel -->
  <rect x="25" y="64" width="535" height="380" rx="14" fill="#F8FAFC" stroke="#2563EB" stroke-width="2"/>
  <rect x="45" y="80" width="265" height="28" rx="7" fill="#2563EB"/>
  <text x="177" y="99" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">左侧：4 步筛出真正在赚钱的竞品广告</text>

  <!-- Funnel stages -->
  <rect x="45" y="124" width="495" height="58" rx="10" fill="#DBEAFE" stroke="#60A5FA" stroke-width="1.5"/>
  <text x="65" y="148" font-size="13" font-weight="700" fill="#1E3A8A">1. 免费全量抓取公开库</text>
  <text x="65" y="170" font-size="11.5" fill="#1E40AF">Meta Ad Library · Google 透明中心 · TikTok 创意中心 · Reddit 侦察号</text>

  <line x1="292" y1="182" x2="292" y2="196" stroke="#2563EB" stroke-width="2"/>
  <polygon points="292,202 286,193 298,193" fill="#2563EB"/>

  <rect x="75" y="204" width="435" height="58" rx="10" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1.8"/>
  <text x="95" y="228" font-size="13" font-weight="700" fill="#92400E">2. 淘汰炮灰，只留“现金牛”赢家</text>
  <text x="95" y="250" font-size="11.5" fill="#78350F">硬标准：① 连续投放 ≥ 30–90 天未关  ② 同角度复制 5–20 个变体</text>

  <line x1="292" y1="262" x2="292" y2="276" stroke="#D97706" stroke-width="2"/>
  <polygon points="292,282 286,273 298,273" fill="#D97706"/>

  <rect x="105" y="284" width="375" height="58" rx="10" fill="#E0E7FF" stroke="#6366F1" stroke-width="1.6"/>
  <text x="125" y="308" font-size="13" font-weight="700" fill="#312E81">3. 拆 5 维转化链（别只抄文案！）</text>
  <text x="125" y="330" font-size="11.5" fill="#3730A3">痛点人群 · 3 秒演示 · 信任背书 · Offer 钩子 · 落地页</text>

  <line x1="292" y1="342" x2="292" y2="356" stroke="#059669" stroke-width="2"/>
  <polygon points="292,362 286,353 298,353" fill="#059669"/>

  <rect x="135" y="364" width="315" height="62" rx="10" fill="#DCFCE7" stroke="#10B981" stroke-width="1.8"/>
  <text x="292" y="390" text-anchor="middle" font-size="13" font-weight="700" fill="#065F46">4. 翻爆款广告帖下方的真实评论区</text>
  <text x="292" y="412" text-anchor="middle" font-size="11.5" fill="#047857">直接拿走买家最后顾虑与竞品软肋</text>

  <!-- Right: $30/day Test Structure -->
  <rect x="585" y="64" width="390" height="380" rx="14" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
  <rect x="605" y="80" width="285" height="28" rx="7" fill="#059669"/>
  <text x="747" y="99" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">右侧：$30/天小预算最小测试结构（Q030）</text>

  <rect x="615" y="126" width="330" height="44" rx="8" fill="#1E293B"/>
  <text x="780" y="153" text-anchor="middle" font-size="12.5" font-weight="700" fill="#F8FAFC">1 Campaign（目标选注册/结账，别选 Traffic）</text>

  <line x1="780" y1="170" x2="780" y2="192" stroke="#059669" stroke-width="2"/>
  <line x1="665" y1="192" x2="895" y2="192" stroke="#059669" stroke-width="2"/>
  <line x1="665" y1="192" x2="665" y2="206" stroke="#059669" stroke-width="2"/>
  <line x1="780" y1="192" x2="780" y2="206" stroke="#059669" stroke-width="2"/>
  <line x1="895" y1="192" x2="895" y2="206" stroke="#059669" stroke-width="2"/>

  <rect x="612" y="208" width="106" height="82" rx="8" fill="#FFFFFF" stroke="#34D399" stroke-width="1.5"/>
  <text x="665" y="232" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065F46">角度 A</text>
  <text x="665" y="256" text-anchor="middle" font-size="11.5" fill="#334155">省时间</text>
  <text x="665" y="276" text-anchor="middle" font-size="11" fill="#64748B">效率痛点</text>

  <rect x="727" y="208" width="106" height="82" rx="8" fill="#FFFFFF" stroke="#34D399" stroke-width="1.5"/>
  <text x="780" y="232" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065F46">角度 B</text>
  <text x="780" y="256" text-anchor="middle" font-size="11.5" fill="#334155">竞品平替</text>
  <text x="780" y="276" text-anchor="middle" font-size="11" fill="#64748B">省钱/去臃肿</text>

  <rect x="842" y="208" width="106" height="82" rx="8" fill="#FFFFFF" stroke="#34D399" stroke-width="1.5"/>
  <text x="895" y="232" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065F46">角度 C</text>
  <text x="895" y="256" text-anchor="middle" font-size="11.5" fill="#334155">直接秀结果</text>
  <text x="895" y="276" text-anchor="middle" font-size="11" fill="#64748B">3 秒奇观</text>

  <!-- Stop loss vs Scale -->
  <rect x="612" y="310" width="336" height="52" rx="8" fill="#FFF1F2" stroke="#FDA4AF" stroke-width="1.5"/>
  <text x="628" y="332" font-size="12" font-weight="700" fill="#9F1239">止损红线（72 小时 / 花满 $30–$50）：</text>
  <text x="628" y="352" font-size="11.5" fill="#BE123C">CTR 极低或 0 注册 → 果断关停换角度，绝不恋战</text>

  <rect x="612" y="374" width="336" height="52" rx="8" fill="#D1FAE5" stroke="#34D399" stroke-width="1.5"/>
  <text x="628" y="396" font-size="12" font-weight="700" fill="#065F46">扩量信号（跑满 7 天）：</text>
  <text x="628" y="416" font-size="11.5" fill="#047857">出现自然陌生人付费 + 回本 ≤ 3月 → 每次加预算 20–30%</text>
</svg>'''

# 04: Reddit & Reviews VoC Mining Loop
SVGS["04-voc-mining-loop.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 460" width="1000" height="460">
  {STYLE}
  <rect width="1000" height="460" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 04：Reddit 与差评区一手需求挖掘 → 过滤伪需求 → VoC 原话转化闭环</text>

  <!-- Column 1: Sources -->
  <rect x="25" y="66" width="280" height="310" rx="14" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
  <rect x="45" y="82" width="240" height="28" rx="7" fill="#2563EB"/>
  <text x="165" y="101" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">1. 四大高情绪真实信源</text>

  <rect x="45" y="126" width="240" height="52" rx="8" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.5"/>
  <text x="60" y="148" font-size="12.5" font-weight="700" fill="#1E3A8A">Reddit 垂直买家子版块</text>
  <text x="60" y="168" font-size="11" fill="#475569">搜 alternative / frustrated / pay</text>

  <rect x="45" y="188" width="240" height="52" rx="8" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.5"/>
  <text x="60" y="210" font-size="12.5" font-weight="700" fill="#1E3A8A">G2 / App Store 2–3 星差评</text>
  <text x="60" y="230" font-size="11" fill="#475569">认真付费用户的结构性吐槽金矿</text>

  <rect x="45" y="250" width="240" height="52" rx="8" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.5"/>
  <text x="60" y="272" font-size="12.5" font-weight="700" fill="#1E3A8A">YouTube / TikTok 测评评论区</text>
  <text x="60" y="292" font-size="11" fill="#475569">抓带问号的高频未满足功能追问</text>

  <rect x="45" y="312" width="240" height="48" rx="8" fill="#DBEAFE"/>
  <text x="165" y="341" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1E40AF">RSS + 轻量 LLM 每日自动去噪推送</text>

  <line x1="305" y1="220" x2="340" y2="220" stroke="#4F46E5" stroke-width="2.5"/>
  <polygon points="348,220 337,213 337,227" fill="#4F46E5"/>

  <!-- Column 2: Filter Gate -->
  <rect x="350" y="66" width="300" height="310" rx="14" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
  <rect x="370" y="82" width="260" height="28" rx="7" fill="#D97706"/>
  <text x="500" y="101" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">2. 真/伪付费需求过滤闸（Q035）</text>

  <rect x="370" y="126" width="260" height="114" rx="10" fill="#ECFDF5" stroke="#10B981" stroke-width="1.6"/>
  <text x="386" y="150" font-size="12.5" font-weight="700" fill="#065F46">✓ 绿灯：真付费需求</text>
  <text x="386" y="174" font-size="11.5" fill="#047857">• 正在花钱买竞品或每周耗时凑合</text>
  <text x="386" y="196" font-size="11.5" fill="#047857">• 卡在赚钱/交差/客户交付关键路径</text>
  <text x="386" y="218" font-size="11.5" fill="#047857">• 能说出具体卡点且愿留资/试早鸟</text>

  <rect x="370" y="252" width="260" height="108" rx="10" fill="#FFF1F2" stroke="#F43F5E" stroke-width="1.6"/>
  <text x="386" y="276" font-size="12.5" font-weight="700" fill="#9F1239">✗ 红灯：伪需求 / 嘴嗨过滤掉</text>
  <text x="386" y="300" font-size="11.5" fill="#BE123C">• 只喊“太贵了想要免费版”</text>
  <text x="386" y="322" font-size="11.5" fill="#BE123C">• 泛泛说“想要个更好用的 AI 助手”</text>
  <text x="386" y="344" font-size="11.5" fill="#BE123C">• 留一句 Cool idea 后彻底失联</text>

  <line x1="650" y1="220" x2="685" y2="220" stroke="#10B981" stroke-width="2.5"/>
  <polygon points="693,220 682,213 682,227" fill="#10B981"/>

  <!-- Column 3: VoC Outputs -->
  <rect x="695" y="66" width="280" height="310" rx="14" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
  <rect x="715" y="82" width="240" height="28" rx="7" fill="#059669"/>
  <text x="835" y="101" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">3. VoC 原话直接变现</text>

  <rect x="715" y="126" width="240" height="66" rx="8" fill="#FFFFFF" stroke="#34D399" stroke-width="1.5"/>
  <text x="730" y="150" font-size="12.5" font-weight="700" fill="#065F46">→ 落地页首屏 H1 与副标题</text>
  <text x="730" y="174" font-size="11.5" fill="#475569">把吐槽原话直接改成 3 秒承诺</text>

  <rect x="715" y="206" width="240" height="66" rx="8" fill="#FFFFFF" stroke="#34D399" stroke-width="1.5"/>
  <text x="730" y="230" font-size="12.5" font-weight="700" fill="#065F46">→ 短视频前 3 秒 Hook 与 FAQ</text>
  <text x="730" y="254" font-size="11.5" fill="#475569">精准化解成交前最后顾虑</text>

  <rect x="715" y="286" width="240" height="74" rx="8" fill="#FFFFFF" stroke="#34D399" stroke-width="1.5"/>
  <text x="730" y="310" font-size="12.5" font-weight="700" fill="#065F46">→ 真诚救火回帖导流 + GEO</text>
  <text x="730" y="332" font-size="11.5" fill="#475569">9:1 原则 + 客观列 3 工具含自己</text>
  <text x="730" y="350" font-size="11" fill="#059669">既拿精准单，又被 ChatGPT 收录</text>

  <rect x="70" y="398" width="860" height="40" rx="10" fill="#0F172A"/>
  <text x="500" y="423" text-anchor="middle" font-size="12.5" font-weight="700" fill="#F8FAFC">避坑口诀：避开同行自嗨版块（r/SaaS）· 紧盯 2–3 星差评 · 永不自造营销黑话，用户怎么骂就怎么写标题</text>
</svg>'''

# 05: Cold Start 0 -> 100 Paying Users
SVGS["05-cold-start-0-to-100.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 450" width="1000" height="450">
  {STYLE}
  <rect width="1000" height="450" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 05：独立产品冷启动破零路线（0 → 10 → 30 → 100 真实付费用户）</text>

  <!-- Step 1: 0 -> 10 -->
  <rect x="30" y="72" width="290" height="250" rx="14" fill="#FFF7ED" stroke="#EA580C" stroke-width="2"/>
  <rect x="48" y="88" width="175" height="28" rx="7" fill="#EA580C"/>
  <text x="135" y="107" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">阶段 1：0 → 10 种子单</text>
  <text x="48" y="140" font-size="13" font-weight="700" fill="#9A3412">目标：证明陌生人真肯付钱</text>
  <text x="48" y="170" font-size="12" fill="#475569">• 停写新功能，执行 14 天破零清单</text>
  <text x="48" y="196" font-size="12" fill="#475569">• 用 Feedback-First 求毒舌吐槽破冰</text>
  <text x="48" y="222" font-size="12" fill="#475569">• 每天 10 条精准 Reddit/X 真人对话</text>
  <text x="48" y="248" font-size="12" fill="#475569">• 亲自代做 + 创世早鸟价消除信任阻力</text>
  <rect x="48" y="274" width="254" height="32" rx="7" fill="#FFEDD5"/>
  <text x="175" y="295" text-anchor="middle" font-size="11.5" font-weight="700" fill="#C2410C">20 个精准用户体验后 0 付费 → 重查定位</text>

  <line x1="320" y1="197" x2="348" y2="197" stroke="#2563EB" stroke-width="2.5"/>
  <polygon points="355,197 345,190 345,204" fill="#2563EB"/>

  <!-- Step 2: 10 -> 30 -->
  <rect x="355" y="72" width="290" height="250" rx="14" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
  <rect x="373" y="88" width="175" height="28" rx="7" fill="#2563EB"/>
  <text x="460" y="107" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">阶段 2：10 → 30 话术收敛</text>
  <text x="373" y="140" font-size="13" font-weight="700" fill="#1E3A8A">目标：砍掉自嗨，沉淀首批信任</text>
  <text x="373" y="170" font-size="12" fill="#475569">• 访谈早期用户：只问过去事实（Mom Test）</text>
  <text x="373" y="196" font-size="12" fill="#475569">• 记下他们当初在搜索框敲的原词</text>
  <text x="373" y="222" font-size="12" fill="#475569">• 抓“夸奖瞬间”拿到前 5 条带数据证言</text>
  <text x="373" y="248" font-size="12" fill="#475569">• 提交 PH / Show HN / 15 个垂直目录</text>
  <rect x="373" y="274" width="254" height="32" rx="7" fill="#DBEAFE"/>
  <text x="500" y="295" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1D4ED8">跑顺首屏 + 60 秒体验 Aha 闭环</text>

  <line x1="645" y1="197" x2="673" y2="197" stroke="#059669" stroke-width="2.5"/>
  <polygon points="680,197 670,190 670,204" fill="#059669"/>

  <!-- Step 3: 30 -> 100 -->
  <rect x="680" y="72" width="290" height="250" rx="14" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
  <rect x="698" y="88" width="212" height="28" rx="7" fill="#059669"/>
  <text x="804" y="107" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">阶段 3：30 → 100 可复用通道</text>
  <text x="698" y="140" font-size="13" font-weight="700" fill="#065F46">目标：建立每周稳定来单引擎</text>
  <text x="698" y="170" font-size="12" fill="#475569">• 上线免登录免费单点微工具（/tools/）</text>
  <text x="698" y="196" font-size="12" fill="#475569">• 建 7:3 买家内容池（别只发同行点赞帖）</text>
  <text x="698" y="222" font-size="12" fill="#475569">• 跑通 3 句极短精准冷邮件（副域名发）</text>
  <text x="698" y="248" font-size="12" fill="#475569">• 启动双向推荐激励，滚起首批口碑</text>
  <rect x="698" y="274" width="254" height="32" rx="7" fill="#D1FAE5"/>
  <text x="825" y="295" text-anchor="middle" font-size="11.5" font-weight="700" fill="#047857">迈入规模化 UGC / SEO / 投流放量</text>

  <!-- Bottom Contrast -->
  <rect x="30" y="346" width="940" height="78" rx="12" fill="#0F172A"/>
  <text x="55" y="376" font-size="13" font-weight="700" fill="#FDA4AF">✗ 硬广话术：“Hi! Check out my new AI SaaS, only $19/mo!” → 99% 秒删封号</text>
  <text x="55" y="406" font-size="13" font-weight="700" fill="#6EE7B7">✓ Feedback-First：“看到你卡在 XX，我写了个小工具，能免费给你试用并请教哪里最难用吗？” → 转化高 5 倍</text>
</svg>'''

# 06: Short-Video UGC & Viral Growth Flywheel
SVGS["06-ugc-flywheel.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 470" width="1000" height="470">
  {STYLE}
  <rect width="1000" height="470" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 06：独立产品短视频 UGC 矩阵与白名单放量飞轮（Q051–Q060）</text>

  <!-- 4 Flywheel Nodes in 2x2 clockwise cycle -->
  <!-- Top-Left: Node 1 -->
  <rect x="40" y="68" width="420" height="155" rx="14" fill="#FFF7ED" stroke="#EA580C" stroke-width="2"/>
  <rect x="58" y="84" width="235" height="26" rx="6" fill="#EA580C"/>
  <text x="175" y="102" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">① 设计 3 秒 Magic Moment 钩子</text>
  <text x="58" y="134" font-size="12.5" fill="#7C2D12">• 砍掉寒暄和 Logo，0.5 秒直接抛前后视觉反差</text>
  <text x="58" y="160" font-size="12.5" fill="#7C2D12">• 真机拍屏幕（Lo-fi 原生感）胜过精致官宣片</text>
  <text x="58" y="186" font-size="12.5" fill="#7C2D12">• 故意留互动悬念，引导评论区追问 What app?</text>

  <!-- Arrow 1 -> 2 -->
  <line x1="460" y1="145" x2="528" y2="145" stroke="#EA580C" stroke-width="2.6"/>
  <polygon points="538,145 525,138 525,152" fill="#EA580C"/>

  <!-- Top-Right: Node 2 -->
  <rect x="540" y="68" width="420" height="155" rx="14" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
  <rect x="558" y="84" width="255" height="26" rx="6" fill="#2563EB"/>
  <text x="685" y="102" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">② 素人 Creator Farm 批量测方差</text>
  <text x="558" y="134" font-size="12.5" fill="#1E3A8A">• 不赌贵价大网红，雇 10–30 个素人开专号日更</text>
  <text x="558" y="160" font-size="12.5" fill="#1E3A8A">• 低保底 + CPM 阶梯 / 开放悬赏池（把风险给算法）</text>
  <text x="558" y="186" font-size="12.5" fill="#1E3A8A">• 每周抓出 1 万+ 爆款 Hook，矩阵换场景翻拍 10 版</text>

  <!-- Arrow 2 -> 3 (down) -->
  <line x1="750" y1="223" x2="750" y2="262" stroke="#2563EB" stroke-width="2.6"/>
  <polygon points="750,272 743,259 757,259" fill="#2563EB"/>

  <!-- Bottom-Right: Node 3 -->
  <rect x="540" y="274" width="420" height="155" rx="14" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
  <rect x="558" y="290" width="265" height="26" rx="6" fill="#059669"/>
  <text x="690" y="308" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">③ 爆款转白名单广告 + 四平台复用</text>
  <text x="558" y="340" font-size="12.5" fill="#065F46">• 自然流跑出高互动爆款 → 拿 Spark / Partnership 授权</text>
  <text x="558" y="366" font-size="12.5" fill="#065F46">• 放进 Meta / TikTok 付费加热放大 10 倍</text>
  <text x="558" y="392" font-size="12.5" fill="#065F46">• 同脚本横铺 TikTok / Reels / Shorts / X 吃四端红利</text>

  <!-- Arrow 3 -> 4 (left) -->
  <line x1="540" y1="352" x2="472" y2="352" stroke="#10B981" stroke-width="2.6"/>
  <polygon points="462,352 475,345 475,359" fill="#10B981"/>

  <!-- Bottom-Left: Node 4 -->
  <rect x="40" y="274" width="420" height="155" rx="14" fill="#F5F3FF" stroke="#7C3AED" stroke-width="2"/>
  <rect x="58" y="290" width="275" height="26" rx="6" fill="#7C3AED"/>
  <text x="195" y="308" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">④ 承接页 1:1 转化 + 成品水印二次裂变</text>
  <text x="58" y="340" font-size="12.5" fill="#4C1D95">• 手机内置浏览器直达同款功能页（配队列防 502）</text>
  <text x="58" y="366" font-size="12.5" fill="#4C1D95">• 优雅 Made with X 水印 + 一键 Remix 复刻按钮</text>
  <text x="58" y="392" font-size="12.5" fill="#4C1D95">• 反向推高 Google 品牌词搜索与新玩法造词热度</text>

  <!-- Arrow 4 -> 1 (up) -->
  <line x1="250" y1="274" x2="250" y2="235" stroke="#7C3AED" stroke-width="2.6"/>
  <polygon points="250,225 243,238 257,238" fill="#7C3AED"/>
</svg>'''

# 07: Traditional SEO vs Term-Creation Growth (Reverse SEO) + Boundaries
SVGS["07-term-creation-vs-seo.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 520" width="1000" height="520">
  {STYLE}
  <rect width="1000" height="520" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 07：传统 SEO vs 反向 SEO“造词增长”完整链路与适用边界（Q063–Q064）</text>

  <!-- Top Row: Traditional SEO -->
  <rect x="25" y="62" width="950" height="92" rx="12" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.8"/>
  <rect x="42" y="76" width="175" height="24" rx="6" fill="#64748B"/>
  <text x="129" y="93" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">传统 SEO（存量卷排名）</text>
  <text x="235" y="93" font-size="12" fill="#475569">顺序：先有搜索需求 → 后建页面</text>

  <rect x="42" y="110" width="190" height="32" rx="7" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="137" y="131" text-anchor="middle" font-size="12" fill="#334155">1. 工具查已有热词</text>
  <line x1="232" y1="126" x2="262" y2="126" stroke="#94A3B8" stroke-width="2"/>
  <polygon points="268,126 260,121 260,131" fill="#94A3B8"/>

  <rect x="270" y="110" width="190" height="32" rx="7" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="365" y="131" text-anchor="middle" font-size="12" fill="#334155">2. 建站铺内容页</text>
  <line x1="460" y1="126" x2="490" y2="126" stroke="#94A3B8" stroke-width="2"/>
  <polygon points="496,126 488,121 488,131" fill="#94A3B8"/>

  <rect x="498" y="110" width="215" height="32" rx="7" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="605" y="131" text-anchor="middle" font-size="12" fill="#334155">3. 与老站/巨头死卷外链</text>
  <line x1="713" y1="126" x2="743" y2="126" stroke="#94A3B8" stroke-width="2"/>
  <polygon points="749,126 741,121 741,131" fill="#94A3B8"/>

  <rect x="751" y="110" width="206" height="32" rx="7" fill="#FEE2E2"/>
  <text x="854" y="131" text-anchor="middle" font-size="12" font-weight="700" fill="#991B1B">新站突围慢（宜打拦截词）</text>

  <!-- Middle Row: Term-Creation Growth (Reverse SEO) -->
  <rect x="25" y="174" width="950" height="176" rx="14" fill="#EFF6FF" stroke="#2563EB" stroke-width="2.2"/>
  <rect x="42" y="188" width="250" height="26" rx="6" fill="#2563EB"/>
  <text x="167" y="206" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">反向 SEO · 造词增长两阶段链路</text>
  <text x="310" y="206" font-size="12.5" font-weight="700" fill="#1E40AF">核心顺序颠倒：页面先于需求存在 · 搜索是传播的副产品</text>

  <rect x="42" y="228" width="168" height="104" rx="10" fill="#FFFFFF" stroke="#60A5FA" stroke-width="1.6"/>
  <text x="126" y="252" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1E3A8A">① 零搜索空位埋页</text>
  <text x="126" y="276" text-anchor="middle" font-size="11.5" fill="#475569">期权思维低成本建页</text>
  <text x="126" y="296" text-anchor="middle" font-size="11" fill="#2563EB">如 /motion/ 对应</text>
  <text x="126" y="314" text-anchor="middle" font-size="11" font-weight="700" fill="#2563EB">Earth Zoom Out</text>

  <line x1="210" y1="280" x2="228" y2="280" stroke="#2563EB" stroke-width="2.2"/>
  <polygon points="234,280 226,275 226,285" fill="#2563EB"/>

  <rect x="235" y="228" width="174" height="104" rx="10" fill="#FFFFFF" stroke="#60A5FA" stroke-width="1.6"/>
  <text x="322" y="252" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1E3A8A">② 社媒奇观引爆</text>
  <text x="322" y="276" text-anchor="middle" font-size="11.5" fill="#475569">3 秒“哇”演示自发转发</text>
  <text x="322" y="296" text-anchor="middle" font-size="11.5" fill="#475569">本质是“共识复制”</text>
  <text x="322" y="316" text-anchor="middle" font-size="11" fill="#2563EB">起量点在社媒而非搜索</text>

  <line x1="409" y1="280" x2="427" y2="280" stroke="#2563EB" stroke-width="2.2"/>
  <polygon points="433,280 425,275 425,285" fill="#2563EB"/>

  <rect x="434" y="228" width="168" height="104" rx="10" fill="#DCFCE7" stroke="#10B981" stroke-width="1.8"/>
  <text x="518" y="252" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065F46">③ 最早页稳拿第 1</text>
  <text x="518" y="276" text-anchor="middle" font-size="11.5" fill="#047857">全网开始搜这个新词</text>
  <text x="518" y="296" text-anchor="middle" font-size="11.5" fill="#047857">最早网页先发占位</text>
  <text x="518" y="316" text-anchor="middle" font-size="11" font-weight="700" fill="#059669">吃满免费搜索第一名</text>

  <line x1="602" y1="280" x2="620" y2="280" stroke="#059669" stroke-width="2.2"/>
  <polygon points="626,280 618,275 618,285" fill="#059669"/>

  <rect x="627" y="228" width="168" height="104" rx="10" fill="#EEF2FF" stroke="#4F46E5" stroke-width="1.8"/>
  <text x="711" y="252" text-anchor="middle" font-size="12.5" font-weight="700" fill="#312E81">④ 常态化造词产能</text>
  <text x="711" y="276" text-anchor="middle" font-size="11.5" fill="#4338CA">持续推新玩法词</text>
  <text x="711" y="296" text-anchor="middle" font-size="11" font-weight="700" fill="#4F46E5">higgsfield katana</text>
  <text x="711" y="316" text-anchor="middle" font-size="11" fill="#4338CA">靠数量对冲单次失败</text>

  <line x1="795" y1="280" x2="813" y2="280" stroke="#4F46E5" stroke-width="2.2"/>
  <polygon points="819,280 811,275 811,285" fill="#4F46E5"/>

  <rect x="820" y="228" width="140" height="104" rx="10" fill="#1E293B"/>
  <text x="890" y="264" text-anchor="middle" font-size="12.5" font-weight="700" fill="#38BDF8">词流量叠加</text>
  <text x="890" y="288" text-anchor="middle" font-size="11.5" fill="#E2E8F0">多新词持续累积</text>
  <text x="890" y="308" text-anchor="middle" font-size="11.5" fill="#34D399">反哺品牌增长</text>

  <!-- Bottom Row: Two Practical Decisions & Hard Boundary -->
  <rect x="25" y="370" width="465" height="126" rx="12" fill="#FFF1F2" stroke="#E11D48" stroke-width="1.8"/>
  <text x="45" y="398" font-size="13.5" font-weight="700" fill="#9F1239">⚠ 绝不能硬套的 3 条边界（反成功学）</text>
  <text x="45" y="424" font-size="12" fill="#BE123C">• 无“3 秒可转发视觉奇观”的后台/重 B 端产品切勿硬造词</text>
  <text x="45" y="448" font-size="12" fill="#BE123C">• 警惕幸存者偏差：外人只看见 2 个爆词，看不见 N 个冷词</text>
  <text x="45" y="472" font-size="12" fill="#BE123C">• 必须先算清连续试错 10 个词哑火时的研发与内容成本</text>

  <rect x="510" y="370" width="465" height="126" rx="12" fill="#ECFDF5" stroke="#10B981" stroke-width="1.8"/>
  <text x="530" y="398" font-size="13.5" font-weight="700" fill="#065F46">✓ 小团队务实替代路：敏捷“跟风追新词” + GEO</text>
  <text x="530" y="424" font-size="12" fill="#047857">• 盯源头在 X/TikTok 而非 Google，第一时间捕捉刚冒头的新玩法词</text>
  <text x="530" y="448" font-size="12" fill="#047857">• 验证 Google Trends 抬头且前 10 弱 → 48h 极速上承接页抢首单</text>
  <text x="530" y="472" font-size="12" fill="#047857">• 追词赚现金流，长期仍须同步沉淀老词、对比页与 GEO 资产</text>
</svg>'''

# 08: Conversion Funnel Diagnosis & AI Transparent Pricing + B2B Shift
SVGS["08-conversion-funnel-pricing.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 480" width="1000" height="480">
  {STYLE}
  <rect width="1000" height="480" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 08：独立产品 4 段转化漏斗诊断基准与 AI 透明定价/B2B 跃迁（Q071–Q079）</text>

  <!-- Left: 4-stage Funnel -->
  <rect x="25" y="64" width="465" height="390" rx="14" fill="#F8FAFC" stroke="#2563EB" stroke-width="2"/>
  <rect x="45" y="80" width="245" height="26" rx="6" fill="#2563EB"/>
  <text x="167" y="98" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">4 段漏斗诊断与参考及格线</text>

  <polygon points="48,124 468,124 446,184 70,184" fill="#DBEAFE" stroke="#3B82F6" stroke-width="1.6"/>
  <text x="258" y="150" text-anchor="middle" font-size="13" font-weight="700" fill="#1E3A8A">① 访问 → 点击注册（及格线：5%–15%）</text>
  <text x="258" y="171" text-anchor="middle" font-size="11.5" fill="#1D4ED8">排障：首屏 5 秒说人话 + 真实动图 + Clarity 录屏</text>

  <polygon points="74,194 442,194 420,254 96,254" fill="#E0E7FF" stroke="#6366F1" stroke-width="1.6"/>
  <text x="258" y="220" text-anchor="middle" font-size="13" font-weight="700" fill="#312E81">② 注册 → 60 秒激活 Aha（40%–70%）</text>
  <text x="258" y="241" text-anchor="middle" font-size="11.5" fill="#4338CA">排障：消灭空白页，预填一键可跑示例样本</text>

  <polygon points="100,264 416,264 394,324 122,324" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1.6"/>
  <text x="258" y="290" text-anchor="middle" font-size="13" font-weight="700" fill="#92400E">③ 激活 → 触发结账页（15%–30%）</text>
  <text x="258" y="311" text-anchor="middle" font-size="11.5" fill="#B45309">排障：先给惊艳预览，在导出/高清处优雅弹墙</text>

  <polygon points="126,334 390,334 368,394 148,394" fill="#D1FAE5" stroke="#10B981" stroke-width="1.8"/>
  <text x="258" y="360" text-anchor="middle" font-size="13" font-weight="700" fill="#065F46">④ 结账页 → 支付成功（30%–60%）</text>
  <text x="258" y="381" text-anchor="middle" font-size="11.5" fill="#047857">排障：透明定价 + 退款保障 + Apple Pay</text>

  <text x="258" y="432" text-anchor="middle" font-size="12" font-weight="700" fill="#0F172A">防流失兜底：开启扣款智能重试 + 取消挽留（暂停/降档）</text>

  <!-- Right: AI Pricing & B2B Shift -->
  <rect x="515" y="64" width="460" height="192" rx="14" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
  <rect x="535" y="80" width="285" height="26" rx="6" fill="#D97706"/>
  <text x="677" y="98" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">AI 产品透明定价 4 铁律（告别黑盒积分）</text>
  <text x="535" y="132" font-size="12.5" fill="#78350F">1. 积分翻译成人话：写明“≈ 50 条视频 / 200 张图”</text>
  <text x="535" y="158" font-size="12.5" fill="#78350F">2. 按钮旁实时标明本次消耗，失败报错自动退积分</text>
  <text x="535" y="184" font-size="12.5" fill="#78350F">3. 经典三档锚定：基础 $19 / 主力 $49 / 团队 $149+</text>
  <text x="535" y="210" font-size="12.5" fill="#78350F">4. 涨价时老用户永久锁旧价，顺手拉出一波续费潮</text>
  <text x="535" y="238" font-size="11.5" font-weight="700" fill="#DC2626">✗ 严禁高算力 AI 产品卖无限制终身买断（会被刷破产）</text>

  <rect x="515" y="274" width="460" height="180" rx="14" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
  <rect x="535" y="290" width="275" height="26" rx="6" fill="#059669"/>
  <text x="672" y="308" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">从 B2C 高流失 → B2B / Agency 高 NRR</text>
  <rect x="535" y="330" width="165" height="60" rx="8" fill="#FFFFFF" stroke="#FDA4AF" stroke-width="1.5"/>
  <text x="617" y="355" text-anchor="middle" font-size="12" font-weight="700" fill="#9F1239">B2C 个人订阅</text>
  <text x="617" y="376" text-anchor="middle" font-size="11" fill="#64748B">$9–$19 · 月流失 15–25%</text>

  <line x1="700" y1="360" x2="732" y2="360" stroke="#059669" stroke-width="2.4"/>
  <polygon points="739,360 729,354 729,366" fill="#059669"/>

  <rect x="741" y="330" width="214" height="60" rx="8" fill="#FFFFFF" stroke="#34D399" stroke-width="1.8"/>
  <text x="848" y="355" text-anchor="middle" font-size="12" font-weight="700" fill="#065F46">Team / Agency 高客单</text>
  <text x="848" y="376" text-anchor="middle" font-size="11" fill="#047857">$149–$499+ · 高留存复购</text>

  <text x="535" y="418" font-size="12" fill="#065F46">只需补 4 个小功能：商业授权无水印 · 团队共享与发票 ·</text>
  <text x="535" y="438" font-size="12" fill="#065F46">批量/API 优先队列 · 品牌一致资产库（从企业邮箱用户挖起）</text>
</svg>'''

# 09: AI Marketing Workflow & Solo Founder 9h/Week Schedule
SVGS["09-ai-marketing-workflow.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 460" width="1000" height="460">
  {STYLE}
  <rect width="1000" height="460" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 09：一手情报驱动的 AI 营销流水线与一人公司每周 9 小时节奏（Q081–Q086）</text>

  <!-- Top: 4-Stage AI Workflow -->
  <rect x="25" y="66" width="218" height="162" rx="12" fill="#EFF6FF" stroke="#2563EB" stroke-width="1.8"/>
  <rect x="42" y="80" width="145" height="24" rx="6" fill="#2563EB"/>
  <text x="114" y="97" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">1. 真实情报落盘</text>
  <text x="42" y="128" font-size="12" fill="#1E3A8A">• intel/competitors.md</text>
  <text x="42" y="152" font-size="12" fill="#1E3A8A">• intel/ads.md（长跑广告）</text>
  <text x="42" y="176" font-size="12" fill="#1E3A8A">• intel/voc-reddit.md</text>
  <text x="42" y="210" font-size="11.5" font-weight="700" fill="#2563EB">绝不空手让 AI 瞎编</text>

  <line x1="243" y1="147" x2="265" y2="147" stroke="#4F46E5" stroke-width="2.2"/>
  <polygon points="271,147 263,142 263,152" fill="#4F46E5"/>

  <rect x="272" y="66" width="218" height="162" rx="12" fill="#EEF2FF" stroke="#4F46E5" stroke-width="1.8"/>
  <rect x="289" y="80" width="150" height="24" rx="6" fill="#4F46E5"/>
  <text x="364" y="97" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">2. AI 聚类提炼弹药</text>
  <text x="289" y="128" font-size="12" fill="#312E81">• 归类 Top 3 高频抱怨</text>
  <text x="289" y="152" font-size="12" fill="#312E81">• 找广告承诺 vs 差评落差</text>
  <text x="289" y="176" font-size="12" fill="#312E81">• 派生 10 组 Hook 与首屏</text>
  <text x="289" y="210" font-size="11.5" font-weight="700" fill="#4F46E5">强制每条引用真实原话</text>

  <line x1="490" y1="147" x2="512" y2="147" stroke="#D97706" stroke-width="2.2"/>
  <polygon points="518,147 510,142 510,152" fill="#D97706"/>

  <rect x="519" y="66" width="218" height="162" rx="12" fill="#FFFBEB" stroke="#D97706" stroke-width="1.8"/>
  <rect x="536" y="80" width="150" height="24" rx="6" fill="#D97706"/>
  <text x="611" y="97" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">3. 人工把关去 AI 味</text>
  <text x="536" y="128" font-size="12" fill="#92400E">• 砍光套话与翻译腔</text>
  <text x="536" y="152" font-size="12" fill="#92400E">• 注入真实细节与局限</text>
  <text x="536" y="176" font-size="12" fill="#92400E">• 真人发帖与私信互动</text>
  <text x="536" y="210" font-size="11.5" font-weight="700" fill="#B45309">严禁全自动机器人刷屏</text>

  <line x1="737" y1="147" x2="759" y2="147" stroke="#059669" stroke-width="2.2"/>
  <polygon points="765,147 757,142 757,152" fill="#059669"/>

  <rect x="766" y="66" width="209" height="162" rx="12" fill="#ECFDF5" stroke="#10B981" stroke-width="1.8"/>
  <rect x="781" y="80" width="155" height="24" rx="6" fill="#059669"/>
  <text x="858" y="97" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">4. 极简归因与算账</text>
  <text x="781" y="128" font-size="12" fill="#065F46">• UTM + 5 核心漏斗事件</text>
  <text x="781" y="152" font-size="12" fill="#065F46">• Clarity 录屏 + 来源问卷</text>
  <text x="781" y="176" font-size="12" fill="#065F46">• 核算 LTV ≥ 3×CAC</text>
  <text x="781" y="210" font-size="11.5" font-weight="700" fill="#059669">数据喂回更新下周弹药</text>

  <!-- Bottom: Solo Founder 9h/week MVM Schedule -->
  <rect x="25" y="254" width="950" height="184" rx="14" fill="#0F172A"/>
  <text x="48" y="284" font-size="14" font-weight="700" fill="#38BDF8">一人公司每周 9 小时最小可行营销节奏表（MVM Schedule · Q084）</text>

  <rect x="48" y="302" width="212" height="114" rx="10" fill="#1E293B" stroke="#38BDF8" stroke-width="1.3"/>
  <text x="64" y="328" font-size="13" font-weight="700" fill="#7DD3FC">周一 · 情报日（1.5h）</text>
  <text x="64" y="354" font-size="11.5" fill="#CBD5E1">扫 3 竞品广告/官网变动</text>
  <text x="64" y="376" font-size="11.5" fill="#CBD5E1">读 AI 推送的高分痛点帖</text>
  <text x="64" y="400" font-size="11.5" font-weight="700" fill="#38BDF8">定本周 1 个主打角度</text>

  <rect x="278" y="302" width="212" height="114" rx="10" fill="#1E293B" stroke="#818CF8" stroke-width="1.3"/>
  <text x="294" y="328" font-size="13" font-weight="700" fill="#C7D2FE">周二/四 · 触达日（3h）</text>
  <text x="294" y="354" font-size="11.5" fill="#CBD5E1">真人回 3–5 条高意向求助</text>
  <text x="294" y="376" font-size="11.5" fill="#CBD5E1">发 5 封带上下文精准私信</text>
  <text x="294" y="400" font-size="11.5" font-weight="700" fill="#A5B4FC">持续拿真人反馈与首单</text>

  <rect x="508" y="302" width="212" height="114" rx="10" fill="#1E293B" stroke="#34D399" stroke-width="1.3"/>
  <text x="524" y="328" font-size="13" font-weight="700" fill="#6EE7B7">周三 · 资产日（2.5h）</text>
  <text x="524" y="354" font-size="11.5" fill="#CBD5E1">产出 1 份长效复利资产：</text>
  <text x="524" y="376" font-size="11.5" fill="#CBD5E1">对比页/微工具/3 条演示片</text>
  <text x="524" y="400" font-size="11.5" font-weight="700" fill="#34D399">每周累加长期流量池</text>

  <rect x="738" y="302" width="214" height="114" rx="10" fill="#1E293B" stroke="#F59E0B" stroke-width="1.3"/>
  <text x="754" y="328" font-size="13" font-weight="700" fill="#FDE68A">周五 · 复盘日（2h）</text>
  <text x="754" y="354" font-size="11.5" fill="#CBD5E1">看 10 条 Clarity 真人录屏</text>
  <text x="754" y="376" font-size="11.5" fill="#CBD5E1">查 UTM 来源与注册转化</text>
  <text x="754" y="400" font-size="11.5" font-weight="700" fill="#FBBF24">修掉本周最大漏斗卡点</text>
</svg>'''

# 10a: Higgsfield AI Deep Breakdown with 3-Layer Evidence Separation (Q091)
SVGS["10-higgsfield-growth-map.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 530" width="1000" height="530">
  {STYLE}
  <rect width="1000" height="530" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 10-1：Higgsfield AI (higgsfield.ai) 增长解剖与“证据三分离”边界图（Q091）</text>

  <!-- Layer 1: Verified Path (Green) -->
  <rect x="25" y="60" width="950" height="156" rx="14" fill="#ECFDF5" stroke="#059669" stroke-width="2.2"/>
  <rect x="45" y="74" width="320" height="26" rx="6" fill="#059669"/>
  <text x="205" y="92" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">第一层 · 已证实核心主链路（一线实证底稿）</text>
  <text x="385" y="92" font-size="12" font-weight="700" fill="#065F46">两阶段反向 SEO 造词增长</text>

  <rect x="45" y="112" width="205" height="86" rx="10" fill="#FFFFFF" stroke="#34D399" stroke-width="1.6"/>
  <text x="147" y="135" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065F46">阶段 1A · 空位埋点</text>
  <text x="147" y="158" text-anchor="middle" font-size="11.5" fill="#334155">Earth Zoom Out 词火前</text>
  <text x="147" y="178" text-anchor="middle" font-size="11" fill="#059669">/motion/... 页面已提前存在</text>

  <line x1="250" y1="155" x2="274" y2="155" stroke="#059669" stroke-width="2.2"/>
  <polygon points="280,155 272,150 272,160" fill="#059669"/>

  <rect x="282" y="112" width="205" height="86" rx="10" fill="#FFFFFF" stroke="#34D399" stroke-width="1.6"/>
  <text x="384" y="135" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065F46">阶段 1B · 社媒引爆共识</text>
  <text x="384" y="158" text-anchor="middle" font-size="11.5" fill="#334155">3 秒电影级视觉奇观转发</text>
  <text x="384" y="178" text-anchor="middle" font-size="11" fill="#059669">热度一度超 GPTs，跟风站出单</text>

  <line x1="487" y1="155" x2="511" y2="155" stroke="#059669" stroke-width="2.2"/>
  <polygon points="517,155 509,150 509,160" fill="#059669"/>

  <rect x="519" y="112" width="200" height="86" rx="10" fill="#FFFFFF" stroke="#34D399" stroke-width="1.6"/>
  <text x="619" y="135" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065F46">阶段 1C · 吃满搜索第 1</text>
  <text x="619" y="158" text-anchor="middle" font-size="11.5" fill="#334155">搜索在传播之后长出来</text>
  <text x="619" y="178" text-anchor="middle" font-size="11" fill="#059669">全网最早页稳拿第 1 与最大流量</text>

  <line x1="719" y1="155" x2="743" y2="155" stroke="#059669" stroke-width="2.2"/>
  <polygon points="749,155 741,150 741,160" fill="#059669"/>

  <rect x="751" y="112" width="204" height="86" rx="10" fill="#D1FAE5" stroke="#059669" stroke-width="1.8"/>
  <text x="853" y="135" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065F46">阶段 2 · 造词常态化产能</text>
  <text x="853" y="158" text-anchor="middle" font-size="11.5" fill="#047857">持续推新词（higgsfield katana</text>
  <text x="853" y="178" text-anchor="middle" font-size="11" font-weight="700" fill="#065F46">28 天暴涨 200 倍至 11.6K）</text>

  <!-- Layer 2: Public Media Dimensions (Blue) -->
  <rect x="25" y="232" width="950" height="114" rx="14" fill="#EFF6FF" stroke="#2563EB" stroke-width="1.8"/>
  <rect x="45" y="246" width="335" height="24" rx="6" fill="#2563EB"/>
  <text x="212" y="263" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">第二层 · 公开报道补充维度（交叉参考，非一手审计）</text>

  <rect x="45" y="282" width="215" height="50" rx="8" fill="#FFFFFF" stroke="#93C5FD"/>
  <text x="152" y="303" text-anchor="middle" font-size="12" font-weight="700" fill="#1E3A8A">从换脸 App 转型</text>
  <text x="152" y="321" text-anchor="middle" font-size="11" fill="#475569">切入浏览器电影级创意工作流</text>

  <rect x="276" y="282" width="215" height="50" rx="8" fill="#FFFFFF" stroke="#93C5FD"/>
  <text x="383" y="303" text-anchor="middle" font-size="12" font-weight="700" fill="#1E3A8A">Higgsfield Earn 激励</text>
  <text x="383" y="321" text-anchor="middle" font-size="11" fill="#475569">按播放表现激励创作者分发</text>

  <rect x="507" y="282" width="215" height="50" rx="8" fill="#FFFFFF" stroke="#93C5FD"/>
  <text x="614" y="303" text-anchor="middle" font-size="12" font-weight="700" fill="#1E3A8A">X 高频微发布</text>
  <text x="614" y="321" text-anchor="middle" font-size="11" fill="#475569">Ship Weekly 制造 24h 刷屏</text>

  <rect x="738" y="282" width="217" height="50" rx="8" fill="#FFFFFF" stroke="#93C5FD"/>
  <text x="846" y="303" text-anchor="middle" font-size="12" font-weight="700" fill="#1E3A8A">多模型聚合 + B2B 跃迁</text>
  <text x="846" y="321" text-anchor="middle" font-size="11" fill="#475569">向广告代理商与企业团队收高 NRR</text>

  <!-- Layer 3: Hard Boundaries & Evidence Gaps (Red/Amber) -->
  <rect x="25" y="362" width="950" height="146" rx="14" fill="#FFF1F2" stroke="#E11D48" stroke-width="2"/>
  <rect x="45" y="376" width="320" height="26" rx="6" fill="#E11D48"/>
  <text x="205" y="394" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">第三层 · 成立边界、偏差警示与证据缺口墙</text>

  <rect x="45" y="414" width="440" height="78" rx="8" fill="#FFFFFF" stroke="#FDA4AF" stroke-width="1.5"/>
  <text x="60" y="436" font-size="12" font-weight="700" fill="#9F1239">为什么不能盲目照搬？（3 条边界）</text>
  <text x="60" y="458" font-size="11.5" fill="#BE123C">• 前提：必须具备 3 秒可转发视觉奇观（后台/B端工具不成立）</text>
  <text x="60" y="478" font-size="11.5" fill="#BE123C">• 偏差：存在幸存者偏差（未见失败冷词）与 SEO 视角偏差</text>

  <rect x="505" y="414" width="450" height="78" rx="8" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.5"/>
  <text x="520" y="436" font-size="12" font-weight="700" fill="#92400E">当前证据缺口（拒绝脑补，待后续补证）：</text>
  <text x="520" y="458" font-size="11.5" fill="#78350F">• 实际付费广告量级与 ROI · 联盟实际占比 · pSEO 批量页总数</text>
  <text x="520" y="478" font-size="11.5" fill="#78350F">• 订阅转化漏斗细节 · 下一步优先补挖：失败词与跟风站复盘</text>
</svg>'''

# 10b: 2x2 Quadrant Matrix of 10 Indie / AI Product Growth Engines
SVGS["10-cases-growth-matrix.svg"] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 540" width="1000" height="540">
  {STYLE}
  <rect width="1000" height="540" rx="16" fill="#FFFFFF"/>
  <text x="500" y="38" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">图 10-2：十大独立与 AI 产品增长引擎定位象限——看清你该抄谁的作业（Q091–Q099）</text>

  <!-- Quadrant Backgrounds -->
  <rect x="85" y="75" width="415" height="200" fill="#EFF6FF"/>
  <rect x="500" y="75" width="415" height="200" fill="#F5F3FF"/>
  <rect x="85" y="275" width="415" height="200" fill="#ECFDF5"/>
  <rect x="500" y="275" width="415" height="200" fill="#FFF7ED"/>

  <!-- Outer Border & Axes -->
  <rect x="85" y="75" width="830" height="400" fill="none" stroke="#CBD5E1" stroke-width="1.8"/>
  <line x1="500" y1="65" x2="500" y2="485" stroke="#334155" stroke-width="2.2"/>
  <polygon points="500,56 494,68 506,68" fill="#334155"/>
  <line x1="75" y1="275" x2="925" y2="275" stroke="#334155" stroke-width="2.2"/>
  <polygon points="935,275 923,269 923,281" fill="#334155"/>

  <!-- Axis Labels -->
  <text x="500" y="505" text-anchor="middle" font-size="13" font-weight="700" fill="#475569">↓ 偏个人消费级（B2C / 高频轻量工具）</text>
  <text x="292" y="96" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1E40AF">【左上】专业 / B2B × 搜索拦截 &amp; 社区口碑</text>
  <text x="708" y="96" text-anchor="middle" font-size="12.5" font-weight="700" fill="#5B21B6">【右上】专业 / Prosumer × 视觉奇观 &amp; 社交裂变</text>
  <text x="292" y="462" text-anchor="middle" font-size="12.5" font-weight="700" fill="#065F46">【左下】个人工具 × 免登微工具 &amp; 长尾 SEO</text>
  <text x="708" y="462" text-anchor="middle" font-size="12.5" font-weight="700" fill="#9A3412">【右下】消费级 App × 素人 UGC 矩阵 &amp; 3 秒钩子</text>

  <text x="42" y="255" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0F172A">拉式</text>
  <text x="42" y="274" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0F172A">搜索</text>
  <text x="42" y="293" text-anchor="middle" font-size="11" fill="#475569">SEO/GEO</text>

  <text x="958" y="255" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0F172A">推式</text>
  <text x="958" y="274" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0F172A">社媒</text>
  <text x="958" y="293" text-anchor="middle" font-size="11" fill="#475569">UGC/病毒</text>

  <!-- Quadrant Cards -->
  <!-- Top-Left -->
  <rect x="108" y="114" width="180" height="62" rx="10" fill="#FFFFFF" stroke="#2563EB" stroke-width="1.8"/>
  <text x="198" y="138" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1E3A8A">Plausible / Tally / Carrd</text>
  <text x="198" y="159" text-anchor="middle" font-size="11" fill="#475569">反巨头定位 + Alternative 词</text>

  <rect x="304" y="114" width="176" height="62" rx="10" fill="#FFFFFF" stroke="#2563EB" stroke-width="1.8"/>
  <text x="392" y="138" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1E3A8A">Cursor（Q096）</text>
  <text x="392" y="159" text-anchor="middle" font-size="11" fill="#475569">零迁移成本 + 开发者口碑</text>

  <rect x="192" y="192" width="215" height="62" rx="10" fill="#FFFFFF" stroke="#3B82F6" stroke-width="1.6"/>
  <text x="299" y="216" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1E3A8A">营销情报 Micro-SaaS（Q099）</text>
  <text x="299" y="237" text-anchor="middle" font-size="11" fill="#475569">Reddit 狗粮报告 + 免登诊断钩子</text>

  <!-- Top-Right -->
  <rect x="520" y="114" width="185" height="66" rx="10" fill="#EDE9FE" stroke="#7C3AED" stroke-width="2.2"/>
  <text x="612" y="138" text-anchor="middle" font-size="13" font-weight="700" fill="#4C1D95">★ Higgsfield AI（Q091）</text>
  <text x="612" y="159" text-anchor="middle" font-size="11" fill="#5B21B6">造词增长 + 3秒奇观 + B2B 跃迁</text>

  <rect x="720" y="114" width="176" height="66" rx="10" fill="#FFFFFF" stroke="#8B5CF6" stroke-width="1.8"/>
  <text x="808" y="138" text-anchor="middle" font-size="12.5" font-weight="700" fill="#5B21B6">Gamma（Q094）</text>
  <text x="808" y="159" text-anchor="middle" font-size="11" fill="#475569">水印裂变 + 创作者转投流</text>

  <rect x="615" y="194" width="195" height="62" rx="10" fill="#FFFFFF" stroke="#8B5CF6" stroke-width="1.8"/>
  <text x="712" y="218" text-anchor="middle" font-size="12.5" font-weight="700" fill="#5B21B6">Lovable / Bolt.new（Q095）</text>
  <text x="712" y="239" text-anchor="middle" font-size="11" fill="#475569">一键出成品晒社交 + 挑战赛</text>

  <!-- Bottom-Left -->
  <rect x="145" y="318" width="295" height="86" rx="10" fill="#FFFFFF" stroke="#10B981" stroke-width="2"/>
  <text x="292" y="348" text-anchor="middle" font-size="13" font-weight="700" fill="#065F46">Remove.bg / 垂直免费工具站（Q097）</text>
  <text x="292" y="372" text-anchor="middle" font-size="11.5" fill="#047857">首屏即工具免登录 + 极致长尾动词 SEO 矩阵</text>
  <text x="292" y="392" text-anchor="middle" font-size="11" fill="#64748B">（另：小团队跟风追新词站亦落在此区）</text>

  <!-- Bottom-Right -->
  <rect x="524" y="306" width="182" height="72" rx="10" fill="#FFFFFF" stroke="#EA580C" stroke-width="2"/>
  <text x="615" y="332" text-anchor="middle" font-size="13" font-weight="700" fill="#9A3412">Cal AI（Q092）</text>
  <text x="615" y="354" text-anchor="middle" font-size="11" fill="#475569">素人 Creator Farm +</text>
  <text x="615" y="370" text-anchor="middle" font-size="11" fill="#475569">3 秒拍照算热量钩子</text>

  <rect x="720" y="306" width="176" height="72" rx="10" fill="#FFFFFF" stroke="#EA580C" stroke-width="1.8"/>
  <text x="808" y="332" text-anchor="middle" font-size="13" font-weight="700" fill="#9A3412">Pieter Levels（Q093）</text>
  <text x="808" y="354" text-anchor="middle" font-size="11" fill="#475569">极速赛马 + X 公开构建</text>
  <text x="808" y="370" text-anchor="middle" font-size="11" fill="#475569">强辨识样片锚定定价</text>

  <text x="708" y="422" text-anchor="middle" font-size="11.5" font-weight="700" fill="#C2410C">注：Higgsfield 横跨“推式奇观”与“拉式搜词”，打通了右上与左下</text>
</svg>'''

for filename, content in SVGS.items():
    ET.fromstring(content)  # Guarantee 100% valid XML
    out_path = OUT_DIR / filename
    out_path.write_text(content, encoding="utf-8")
    print(f"Generated {out_path.name:38s} ({len(content):5d} bytes)")

print(f"\nAll {len(SVGS)} pure vector SVGs validated and saved to {OUT_DIR}")
