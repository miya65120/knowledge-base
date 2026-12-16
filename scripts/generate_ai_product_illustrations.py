#!/usr/bin/env python3
"""Generate header illustrations for kbs/ai-product (SVG source + rendered PNG)."""

from pathlib import Path
import math
import subprocess

ROOT = Path(__file__).resolve().parent.parent / "kbs" / "ai-product"
SVG_DIR = ROOT / "assets" / "svg"
IMG_DIR = ROOT / "assets" / "images"

FONT = "PingFang SC, Hiragino Sans GB, RODE Noto Sans CJK SC R, sans-serif"
MONO = "SF Mono, Menlo, Monaco, monospace"

DEFS = """
  <defs>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#E2E8F0" stroke-width="0.8" opacity="0.6"/>
      <circle cx="0" cy="0" r="1.2" fill="#CBD5E1" opacity="0.8"/>
    </pattern>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FAF8F5"/>
      <stop offset="55%" stop-color="#F6F9FC"/>
      <stop offset="100%" stop-color="#EEF5F3"/>
    </linearGradient>
    <linearGradient id="teal" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#14B8A6"/><stop offset="100%" stop-color="#0F766E"/>
    </linearGradient>
    <linearGradient id="orange" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FB923C"/><stop offset="100%" stop-color="#EA580C"/>
    </linearGradient>
    <linearGradient id="indigo" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#818CF8"/><stop offset="100%" stop-color="#4338CA"/>
    </linearGradient>
    <linearGradient id="amber" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FBBF24"/><stop offset="100%" stop-color="#D97706"/>
    </linearGradient>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%">
      <feDropShadow dx="0" dy="8" stdDeviation="12" flood-color="#0F172A" flood-opacity="0.08"/>
    </filter>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0D9488"/>
    </marker>
  </defs>
"""

HEAD = '<rect width="1600" height="900" fill="url(#bg)"/><rect width="1600" height="900" fill="url(#grid)"/>'


def title(sub, head, accent="#0F766E"):
    return (
        f'<text x="80" y="92" font-family="{FONT}" font-size="26" fill="{accent}" font-weight="600">{sub}</text>'
        f'<text x="80" y="156" font-family="{FONT}" font-size="50" fill="#0F172A" font-weight="700">{head}</text>'
    )


def footer(note):
    return f'<text x="80" y="846" font-family="{FONT}" font-size="20" fill="#64748B">{note}</text>'


def card(x, y, w, h, fill="#FFFFFF", stroke="#E2E8F0"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="{fill}" stroke="{stroke}" stroke-width="1.5" filter="url(#shadow)"/>'


def txt(x, y, s, size=24, fill="#334155", weight="400", family=FONT, anchor="start"):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>'


def svg_roadmap():
    body = title("AI 产品 · 实战路线图", "从一个想法，到一门可运行的小生意")
    stages = [
        ("00", "认知与机会判断", "先搞懂什么值得做", "teal"),
        ("01", "需求获取与验证", "找到真痛点", "orange"),
        ("02", "产品定义与 MVP", "划清第一版边界", "indigo"),
        ("03", "开发与交付", "用 AI 加速做出来", "amber"),
        ("04-05", "营销 · 运行", "获客、定价、留存", "teal"),
    ]
    x0 = 80
    w = 272
    gap = 24
    for i, (num, name, desc, grad) in enumerate(stages):
        x = x0 + i * (w + gap)
        body += card(x, 250, w, 240)
        body += f'<rect x="{x}" y="250" width="{w}" height="10" rx="5" fill="url(#{grad})"/>'
        body += txt(x + 22, 312, num, 22, "#0D9488", "700", MONO)
        body += txt(x + 22, 364, name, 25, "#0F172A", "600")
        body += txt(x + 22, 410, desc, 19, "#64748B")
        if i < len(stages) - 1:
            body += (
                f'<line x1="{x+w+4}" y1="370" x2="{x+w+gap-4}" y2="370" '
                f'stroke="#0D9488" stroke-width="3" marker-end="url(#arrow)"/>'
            )
    body += card(80, 540, 1440, 200, "#F0FDFA", "#99F6E4")
    body += txt(110, 596, "贯穿全程的三条纪律", 24, "#0F766E", "600")
    body += txt(110, 646, "证据优先：没有用户 / 竞品 / 付费证据的打分一律按低分处理", 22, "#334155")
    body += txt(110, 690, "成本优先：先算 LTV 与 CAC，再谈增长；先做低成本渠道，再考虑投放", 22, "#334155")
    body += txt(870, 646, "边界优先：明确第一版不做什么，高合规结论一律不碰", 22, "#334155")
    body += footer("本库整理自公开会议纪要、学习讲义与案例册；案例数字均为原资料主张或演示示例")
    return body


def svg_opportunity():
    body = title("机会判断 · 7 问框架", "打分不是证明能做成，而是尽早发现假设不成立")
    qs = [
        ("Q1", "用户是谁", "具体、找得到"),
        ("Q2", "现在怎么解决", "有替代方案"),
        ("Q3", "AI 压缩多少", "省时省钱"),
        ("Q4", "结果可展示", "可传播"),
        ("Q5", "为何回来", "有复用场景"),
        ("Q6", "低成本渠道", "不靠大额投放"),
        ("Q7", "合规可控", "边界清楚"),
    ]
    w = 196
    gap = 14
    for i, (q, name, key) in enumerate(qs):
        x = 80 + i * (w + gap)
        body += card(x, 230, w, 160)
        body += txt(x + 18, 282, q, 22, "#0D9488", "700", MONO)
        body += txt(x + 18, 326, name, 21, "#0F172A", "600")
        body += txt(x + 18, 364, key, 17, "#64748B")
    body += card(80, 430, 1440, 250, "#FFFFFF")
    body += txt(110, 486, "评分规则", 24, "#0F172A", "600")
    body += txt(110, 532, "0 分 = 说不清 / 无证据      1 分 = 有判断、无用户证据      2 分 = 有访谈 / 竞品 / 付费证据", 22, "#334155")
    body += f'<rect x="110" y="566" width="560" height="34" rx="17" fill="url(#teal)"/>'
    body += txt(130, 590, "10 分以上  →  进入轻量验证", 21, "#FFFFFF", "600")
    body += f'<rect x="700" y="566" width="560" height="34" rx="17" fill="url(#orange)"/>'
    body += txt(720, 590, "8 分以下  →  调整用户 / 任务 / 渠道", 21, "#FFFFFF", "600")
    body += txt(110, 642, "最容易自欺的两项：Q2 没有替代方案 = 可能是假需求；Q6 想不出低成本渠道 = 只适合大预算团队", 20, "#B45309")
    body += footer("框架来自出海课程讲义模块 2；阈值是教学建议，不是统计规律")
    return body


def svg_longtail():
    body = title("长尾需求 · 关键词挖需", "大家看得到的热搜没意义，海量数据里的搜索结构才是机会")
    steps = [
        ("挖掘数据", "从关键词报告 / 平台数据导出", "teal"),
        ("分类需求", "按任务聚成需求类别", "indigo"),
        ("特征数据", "看词缀、年龄、地区等字段", "orange"),
        ("搜索结构", "找反复出现的行动模式", "amber"),
    ]
    w = 320
    gap = 30
    for i, (name, desc, grad) in enumerate(steps):
        x = 90 + i * (w + gap)
        body += card(x, 230, w, 170)
        body += f'<rect x="{x}" y="230" width="{w}" height="10" rx="5" fill="url(#{grad})"/>'
        body += txt(x + 24, 296, name, 26, "#0F172A", "600")
        body += txt(x + 24, 344, desc, 19, "#64748B")
        if i < 3:
            body += f'<line x1="{x+w+4}" y1="315" x2="{x+w+gap-4}" y2="315" stroke="#0D9488" stroke-width="3" marker-end="url(#arrow)"/>'
    body += card(90, 440, 1380, 240, "#F0FDFA", "#99F6E4")
    body += txt(120, 494, "五个可迁移角度", 24, "#0F766E", "600")
    angles = [
        "搜索结构反推需求", "特定人群反推搜索词", "冷门小众单一查询",
        "旧产品转成新服务", "词缀找最近需求",
    ]
    for i, a in enumerate(angles):
        col = i % 3
        row = i // 3
        x = 120 + col * 450
        y = 548 + row * 60
        body += f'<circle cx="{x+12}" cy="{y-8}" r="8" fill="#0D9488"/>'
        body += txt(x + 34, y, a, 22, "#334155")
    body += txt(120, 660, "筛选底线：搜到就能用 · 可批量交付 · 有现成渠道 · 避开主战场 · 合规可控", 20, "#B45309")
    body += footer("整理自 chuhai-xuexi 公开学习笔记；流量与收入为原笔记主张，未经独立核实")
    return body


def svg_compiler():
    body = title("需求编译器 · 四步编译", "模糊愿望不能直接开工，可执行需求要带用户、证据、验收与边界")
    body += card(80, 240, 360, 220, "#FEF3C7", "#FCD34D")
    body += txt(110, 296, "输入：模糊需求", 22, "#B45309", "600")
    body += txt(110, 344, "「做个帮人写文案的 AI 工具」", 20, "#78350F")
    body += txt(110, 388, "是愿望，不是任务", 20, "#B45309")
    body += f'<line x1="450" y1="350" x2="510" y2="350" stroke="#0D9488" stroke-width="3" marker-end="url(#arrow)"/>'
    body += card(520, 225, 560, 250)
    body += txt(550, 280, "编译器：四步", 24, "#0F172A", "600")
    steps = ["1 收窄用户", "2 锁定任务：输入 → 处理 → 输出", "3 补证据：访谈 / 竞品 / 付费", "4 定验收与边界"]
    for i, s in enumerate(steps):
        body += txt(550, 328 + i * 40, s, 21, "#334155")
    body += f'<line x1="1090" y1="350" x2="1150" y2="350" stroke="#0D9488" stroke-width="3" marker-end="url(#arrow)"/>'
    body += card(1160, 240, 360, 220, "#F0FDFA", "#99F6E4")
    body += txt(1190, 296, "输出：可执行任务", 22, "#0F766E", "600")
    body += txt(1190, 344, "用户可找到 · 任务可开工", 20, "#134E4A")
    body += txt(1190, 388, "验收可判断 · 边界写清楚", 20, "#134E4A")
    body += card(80, 520, 1440, 190)
    body += txt(110, 574, "交给 AI 或开发前的六项自检", 24, "#0F172A", "600")
    body += txt(110, 622, "□ 用户具体到能在某渠道找到   □ 任务写成输入/处理/输出   □ 至少一条真实证据", 20, "#334155")
    body += txt(110, 668, "□ 验收可被判断   □ 写明第一版不做什么   □ 外部授权步骤单独列出并确认", 20, "#334155")
    body += footer("整理自 Goal Compiler（需求编译器）项目定位；该 Skill 标记为未实测，此处提取的是编译思路")
    return body


def svg_funnel():
    body = title("单位经济 · 转化漏斗", "增长不创造利润，只有 LTV 大于 CAC 时增长才放大收益")
    body += card(80, 220, 660, 200, "#F0FDFA", "#99F6E4")
    body += txt(110, 276, "能不能长期赚钱 = LTV 是否大于 CAC", 25, "#0F766E", "600")
    body += txt(110, 326, "演示：月订阅 6.99 × 留存 3 月 ≈ LTV 20.97；CAC 12 → 比值 1.75", 19, "#334155")
    body += txt(110, 370, "若留存只剩 1 月 → LTV 6.99 < CAC 12 → 买量越多亏越多", 19, "#B45309")
    body += card(770, 220, 750, 200)
    body += txt(800, 276, "热闹指标 ≠ 答案", 24, "#0F172A", "600")
    body += txt(800, 322, "下载 / 注册 / 访问 / 等待名单 / 播放量 → 只说明有人看见", 19, "#64748B")
    body += txt(800, 366, "真正关键：核心动作 · 付费 · 第 7 天回访 · 推荐 · 回本周期", 19, "#334155")
    body += txt(80, 480, "转化漏斗拆解（按渠道 × 国家 × 设备 × 内页下钻）", 24, "#0F172A", "600")
    funnel = ["访问", "注册", "首次试用", "发起结账", "付款成功", "复购 / 续费"]
    w = 210
    for i, f in enumerate(funnel):
        x = 90 + i * 245
        h = 120 - i * 10
        y = 520 + i * 5
        body += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="url(#teal)" opacity="{0.95 - i*0.08}"/>'
        body += txt(x + w/2, y + h/2 + 8, f, 21, "#FFFFFF", "600", anchor="middle")
        if i < len(funnel) - 1:
            body += f'<line x1="{x+w+6}" y1="{y+h/2}" x2="{x+w+gap-6 if False else x+w+38}" y2="{y+h/2}" stroke="#0D9488" stroke-width="3" marker-end="url(#arrow)"/>'
    body += txt(80, 720, "事件口径不要混用：人数 / 会话 / 事件次数分开；支付结果以服务端核验为准", 20, "#B45309")
    body += footer("整理自出海课程讲义认知 2/4 与 iOS 开发会议；所有数字为演示算例，非真实战绩")
    return body


def svg_validation():
    body = title("验证路线 · 7 天与 90 天", "用最低成本找到让想法不成立的假设，越早证伪代价越小")
    days = ["D1 认知", "D2 收窄用户", "D3 拆竞品", "D4 一句话", "D5 MVP 边界", "D6 选渠道", "D7 决定"]
    w = 190
    gap = 12
    for i, d in enumerate(days):
        x = 80 + i * (w + gap)
        body += card(x, 230, w, 120, "#FFFFFF")
        body += txt(x + 18, 286, d, 20, "#0F172A", "600")
        if i < 6:
            body += f'<line x1="{x+w+2}" y1="290" x2="{x+w+gap-2}" y2="290" stroke="#0D9488" stroke-width="2.5" marker-end="url(#arrow)"/>'
    phases = [
        ("1–14 天", "用户与任务", "20 人名单 / 5 次访谈", "teal"),
        ("15–30 天", "页面与 demo", "landing / 首批邮箱", "indigo"),
        ("31–50 天", "MVP", "10 个试用 / 行为数据", "orange"),
        ("51–70 天", "渠道", "10 篇内容 / 100 封邮件", "amber"),
        ("71–90 天", "付费与留存", "3–10 个付费 / 回访", "teal"),
    ]
    w2 = 272
    for i, (t, name, out, grad) in enumerate(phases):
        x = 80 + i * (w2 + 24)
        body += card(x, 410, w2, 200)
        body += f'<rect x="{x}" y="410" width="{w2}" height="10" rx="5" fill="url(#{grad})"/>'
        body += txt(x + 20, 466, t, 20, "#0D9488", "700", MONO)
        body += txt(x + 20, 510, name, 24, "#0F172A", "600")
        body += txt(x + 20, 556, out, 17, "#64748B")
    body += card(80, 650, 1440, 110, "#FEF3C7", "#FCD34D")
    body += txt(110, 700, "停止信号：找不到 5 个愿聊的用户 · 说「有用」但不留邮箱不付费 · 想不出低成本渠道 · 强行做订阅", 20, "#78350F")
    body += txt(110, 738, "进入开发前：用户说不清 / 5 人不愿聊 / 无人表达付费意向 / 不知道第一个渠道 → 回到第 2–3 天", 20, "#78350F")
    body += footer("整理自出海课程讲义模块 5 与 AI 产品开发会议 7 天 MVP 行动项；天数门槛为教学建议")
    return body


def svg_grid(sub, head, cards, footer_note, cols=4, accent="#0F766E"):
    """Generic grid illustration: cards = [(kicker, title, desc, grad), ...]."""
    body = title(sub, head, accent)
    n = len(cards)
    cols = min(cols, n)
    rows = math.ceil(n / cols)
    card_w = (1440 - (cols - 1) * 24) / cols
    card_h = min(210, (720 - 240 - (rows - 1) * 24) / rows)
    for i, (kicker, name, desc, grad) in enumerate(cards):
        r, c = divmod(i, cols)
        x = 80 + c * (card_w + 24)
        y = 240 + r * (card_h + 24)
        body += card(x, y, card_w, card_h)
        body += f'<rect x="{x}" y="{y}" width="{card_w}" height="9" rx="4" fill="url(#{grad})"/>'
        fs_name = 23 if card_w > 300 else 20
        fs_desc = 18 if card_w > 300 else 16
        body += txt(x + 20, y + 58, kicker, 18, "#0D9488", "700", MONO)
        body += txt(x + 20, y + 104, name, fs_name, "#0F172A", "600")
        body += txt(x + 20, y + 150, desc, fs_desc, "#64748B")
        if len(desc) > 18:
            body += txt(x + 20, y + 178, desc[18:], fs_desc, "#64748B")
    body += footer(footer_note)
    return body


def svg_06_statement():
    cards = [
        ("WHO", "具体用户", "能在某渠道找到的人", "teal"),
        ("INPUT", "最小输入", "用户现成就有的材料", "indigo"),
        ("OUTPUT", "可交付结果", "能截图、导出、直接用", "orange"),
        ("PAGE", "落地页 H1", "Turn X into Y for Z", "amber"),
    ]
    return svg_grid("产品定义 · 一句话", "说不清「谁、输入、结果」，就没有 MVP", cards,
                    "整理自 OPC 方向剧本与落地页文案模板；示例均为教学演示")


def svg_06_boundary():
    cards = [
        ("Q1", "一个假设", "第一版只验证一个", "teal"),
        ("Q2", "最小输入输出", "人肉能先跑一遍", "indigo"),
        ("Q3", "人肉验证", "先跑通 5 个真实用户", "orange"),
        ("Q4", "不做清单", "明确写出不做什么", "amber"),
        ("Q5", "停止信号", "提前定淘汰标准", "teal"),
    ]
    return svg_grid("MVP 边界 · 五问", "划清第一版不做什么，才能真正做完做什么", cards,
                    "整理自 OPC 方向剧本与 iOS 开发会议；淘汰信号为教学建议", cols=5)


def svg_06_directions():
    cards = [
        ("01", "Listing Video", "卖家广告素材", "teal"),
        ("02", "InterviewLoop", "面试练习反馈", "indigo"),
        ("03", "ClientBrief", "提案与报价", "orange"),
        ("04", "CourseClipper", "长内容再利用", "amber"),
        ("05", "ContractBrief", "合同理解辅助", "teal"),
        ("06", "Listing QA", "上架前检查", "indigo"),
        ("07", "Sleep Journal", "睡眠情绪日志", "orange"),
        ("08", "DevDocs Fix", "报错修复步骤", "amber"),
        ("09", "Voice Localize", "视频字幕配音", "teal"),
        ("10", "Meal Logger", "饮食拍照记录", "indigo"),
    ]
    return svg_grid("方向剧本 · 10 个", "每个方向都要有用户、MVP、渠道、淘汰标准", cards,
                    "整理自 OPC AI App 出海方向剧本；优先级为教学建议，非实测战绩", cols=5)


def svg_06_ios():
    cards = [
        ("硬件", "Mac + Xcode", "iOS 打包调试必需", "teal"),
        ("账号", "99 美金", "开发者账号硬门槛", "amber"),
        ("工具", "AI coding", "Cursor 起步到 Codex", "indigo"),
        ("类型", "工具类优先", "不碰直播社交交易", "orange"),
    ]
    return svg_grid("iOS 立项 · 门槛", "第一款的目标不是赚钱，是跑通上架 SOP", cards,
                    "整理自 iOS AI App 开发分享会；99 美金与工时为分享者个人经历")


def svg_07_coding():
    cards = [
        ("01", "复杂度", "认知负载 / 变更放大", "teal"),
        ("02", "Spec", "代码前把设计做完", "indigo"),
        ("03", "代码纪律", "让读赢，不让写赢", "orange"),
        ("04", "测试", "把未知映射到已知", "amber"),
        ("05", "契约", "幂等 / 乐观并发", "teal"),
        ("06", "Agent", "控制流的新维度", "indigo"),
    ]
    return svg_grid("AI 编程 · 工程纪律", "AI 让写便宜，没让写对和能维护变便宜", cards,
                    "整理自 AI Coding Knowledge Framework 九个模块；数字为原框架引用", cols=3)


def svg_07_runtime():
    cards = [
        ("TURN", "turn / run", "一轮响应 / 多次轮次", "teal"),
        ("QUEUE", "steering", "优先于 follow-up", "indigo"),
        ("HOOK", "prepareRequest", "每次请求前运行", "orange"),
        ("HOOK", "finishTurn", "收口决定去留", "amber"),
        ("STATE", "settled", "看到片段≠执行完成", "teal"),
        ("SAFE", "副作用幂等", "取消不回滚已写入", "indigo"),
    ]
    return svg_grid("Agent 运行时 · 精要", "不是 while 黑盒，而是有边界的可控调度", cards,
                    "整理自 Pi v1.5.0 14 章源码课程；概念为源码级归纳", cols=3)


def svg_07_sop():
    cards = [
        ("1", "找 idea", "从真实反馈开始", "teal"),
        ("2", "交给 AI", "先框架再迭代", "indigo"),
        ("3", "备环境", "Mac/Xcode/账号", "orange"),
        ("4", "Xcode 测", "订阅要真机", "amber"),
        ("5", "打包", "Clean→Build→Archive", "teal"),
        ("6", "上架资料", "截图/隐私/关键词", "indigo"),
    ]
    return svg_grid("上架 SOP · 六步", "把坑的位置标出来，第二个 App 才会更快", cards,
                    "整理自 iOS AI App 开发分享会 workflow / appendix 页面", cols=3)


def svg_08_channel():
    cards = [
        ("ASO", "App Store", "关键词搜索流量", "teal"),
        ("TRUST", "社群", "启动第一批下载", "indigo"),
        ("CONTENT", "小红书", "内容洼地与需求发现", "orange"),
        ("GLOBAL", "X", "海外曝光与连接", "amber"),
    ]
    return svg_grid("渠道接力 · 冷启动", "渠道不是互斥选项，是按信任排的接力棒", cards,
                    "整理自 iOS AI App 开发分享会 growth 页；曝光数字为个人经历")


def svg_08_brand():
    cards = [
        ("1-2", "服务谁/替代什么", "用户与旧流程", "teal"),
        ("3-4", "交付什么/怎么信任", "结果与信任状", "indigo"),
        ("5-6", "价格/传播钩子", "定价与可展示", "orange"),
        ("7-8", "不可复制/迁移点", "学结构不学资源", "amber"),
    ]
    return svg_grid("品牌拆解 · 八问", "拆品牌不是评 UI，是回答能迁移什么", cards,
                    "整理自 AI App 出海品牌拆解手册（10 个样本）", cols=4)


def svg_08_ads():
    cards = [
        ("原则", "先搜索后展示", "小预算跑 7-14 天", "teal"),
        ("人群", "具体使用者", "人群对齐关键词", "indigo"),
        ("转化", "四层漏斗", "学习/下载/打开/深入", "orange"),
        ("节奏", "三阶段", "验证→砍词→分组", "amber"),
    ]
    return svg_grid("小预算投放 · 漏斗", "先验证转化可追踪，再考虑放大预算", cards,
                    "整理自 Google Ads 小预算推广计划；关键词与预算为教学示例")


def svg_09_pricing():
    cards = [
        ("订阅", "持续使用", "免费层教育用户", "teal"),
        ("买断", "单点价值", "功能明确一次性", "indigo"),
        ("环节", "关键动作", "先见价值再付费", "orange"),
        ("地区", "差异定价", "按购买力分区", "amber"),
    ]
    return svg_grid("收费模式 · 地区定价", "定价反映使用频率与成本，不是拍脑袋", cards,
                    "整理自 iOS AI App 开发分享会 business 页；定价倍数为个人经验")


def svg_09_ltv():
    cards = [
        ("LTV", "生命周期价值", "用户贡献总收入", "teal"),
        ("CAC", "获客成本", "获得付费用户成本", "indigo"),
        ("真答案", "核心动作/付费", "第 7 天回访/推荐", "orange"),
        ("陷阱", "热闹指标", "下载量不等于答案", "amber"),
    ]
    return svg_grid("LTV · 留存 · 复购", "只有 LTV 大于 CAC，增长才放大收益", cards,
                    "整理自学习 guide 认知 2/4；LTV/CAC 数字为教学演示算例")


def svg_09_ops():
    cards = [
        ("时间", "SOP 复用", "首款 100h→后续 4-5h", "teal"),
        ("成本", "token 纪律", "模型成本不吃毛利", "indigo"),
        ("工具", "四类自动化", "日报/热榜/竞品/政策", "orange"),
        ("边界", "人工兜底", "发布前核对与验证", "amber"),
    ]
    return svg_grid("成本 · 运营自动化", "重复劳动交给工具，判断与信任留给人", cards,
                    "整理自 iOS 商业页与工程内运营工具；工时为个人经历")


def svg_10_cases():
    cards = [
        ("01", "Cal AI", "拍照记热量", "teal"),
        ("02", "Photoroom", "一键修图", "indigo"),
        ("03", "Gamma", "想法到演示", "orange"),
        ("04", "ChatPDF", "问文档", "amber"),
        ("05", "HeyGen", "文本到口播", "teal"),
        ("06", "Lovart", "视觉工作流", "indigo"),
        ("07", "Captions", "字幕剪辑", "orange"),
        ("08", "ElevenLabs", "语音 API", "amber"),
        ("09", "Interior AI", "图像生成", "teal"),
        ("10", "Calm/Wysa", "情绪陪伴", "indigo"),
    ]
    return svg_grid("竞品案例 · 10 个", "学可迁移机制，不复制资源密集打法", cards,
                    "整理自 AI App 出海竞品案例学习册；案例来自公开页面", cols=5)


def svg_10_pool():
    cards = [
        ("来源", "多场会议", "iOS/产品/出海分享", "teal"),
        ("长尾", "141 条笔记", "关键词挖需实战", "indigo"),
        ("冷启动", "渠道案例", "社群/小红书/X", "orange"),
        ("查法", "按问题索引", "不知道做什么→案例", "amber"),
    ]
    return svg_grid("案例池 · 实战索引", "按问题检索案例，而不是按来源翻找", cards,
                    "本页为工程内多场会议与案例资料索引；数字均为原始主张")


def svg_11_toolbox():
    cards = [
        ("阶段 0", "机会判断", "七问打分表", "teal"),
        ("阶段 1", "需求验证", "一句话/停止信号", "indigo"),
        ("阶段 2-3", "定义与开发", "不做清单/自检", "orange"),
        ("阶段 4", "上架 SOP", "六步清单", "amber"),
        ("阶段 5", "营销运营", "渠道/LTV 周报", "teal"),
        ("落地页", "文案模板", "H1/Sub/CTA/Proof", "indigo"),
    ]
    return svg_grid("工具箱 · 模板清单", "把每章动作压成可复制、可打勾的清单", cards,
                    "本页模板由各章汇总；阈值与金额为教学示例", cols=3)


def svg_11_source():
    cards = [
        ("等级", "A/B/C/D", "官方/报告/公开页/经验", "teal"),
        ("三类", "经验/演示/事实", "承诺/算例/需核查", "indigo"),
        ("版权", "短摘录转述", "不搬全文不贴逐字稿", "orange"),
        ("引用", "来源与边界", "回溯路径与时效", "amber"),
    ]
    return svg_grid("来源 · 版权边界", "可信度来自登记，不是来自说得多确定", cards,
                    "整理自来源登记表/证据登记表/逐字稿处理流程")


def svg_build_flow():
    body = title("AI 产品 · 知识库构建流程", "从散落素材到可查可用的知识库")
    cols = [
        ("01", "输入源", "五类有出处的素材", "indigo", [
            ("会议纪要", "AI 产品会 + iOS 开发会"),
            ("课程讲义", "学习指南 + 方向剧本"),
            ("案例册", "竞品拆解 + 品牌拆解"),
            ("长尾笔记", "141 条搜索需求"),
            ("工程源码", "AI 编程 + Pi 运行时"),
        ]),
        ("02", "加工", "重组，而不是搬运", "teal", [
            ("筛选重组", "按问题重新编排"),
            ("生命周期映射", "需求—开发—营销—运行"),
            ("来源分级", "A/B/C/D + 边界标注"),
            ("框架提炼", "方法转清单与打分表"),
            ("配图与构建", "SVG→PNG + build_site"),
        ]),
        ("03", "产出", "四库之一", "amber", [
            ("8 章 + 工具箱", "25 篇文档"),
            ("四阶段门户", "按阶段切入"),
            ("23 张配图", "统一网格版式"),
            ("全文检索索引", "站内可搜"),
            ("全站 101 篇", "可检索可发布"),
        ]),
    ]
    w = 420
    gap = 90
    for i, (num, name, desc, grad, items) in enumerate(cols):
        x = 80 + i * (w + gap)
        body += card(x, 215, w, 76)
        body += f'<rect x="{x}" y="215" width="{w}" height="10" rx="5" fill="url(#{grad})"/>'
        body += txt(x + 24, 258, num, 24, "#0D9488", "700", MONO)
        body += txt(x + 88, 256, name, 30, "#0F172A", "600")
        body += txt(x + 24, 282, desc, 18, "#64748B")
        if i < 2:
            body += (
                f'<line x1="{x+w+8}" y1="253" x2="{x+w+gap-8}" y2="253" '
                f'stroke="#0D9488" stroke-width="3" marker-end="url(#arrow)"/>'
            )
        for j, (item, note) in enumerate(items):
            y = 315 + j * 80
            body += card(x, y, w, 68)
            body += txt(x + 24, y + 29, item, 23, "#0F172A", "600")
            body += txt(x + 24, y + 53, note, 18, "#64748B")
    body += card(80, 720, 1440, 92, "#F0FDFA", "#99F6E4")
    body += txt(110, 758, "贯穿全程的纪律", 24, "#0F766E", "600")
    body += txt(110, 794, "经验≠承诺 · 演示算例≠真实战绩 · 政策结论需核查 · 逐字稿只做转述引用", 20, "#334155")
    body += footer("本库整理自公开会议纪要、学习讲义与案例册；案例数字均为原资料主张或演示示例")
    return body


IMAGES = [
    ("00-ai-product-roadmap", svg_roadmap),
    ("01-opportunity-framework", svg_opportunity),
    ("02-longtail-demand", svg_longtail),
    ("03-requirement-compiler", svg_compiler),
    ("04-cold-start-funnel", svg_funnel),
    ("05-seven-day-validation", svg_validation),
    ("06-product-statement", svg_06_statement),
    ("06-mvp-boundary", svg_06_boundary),
    ("06-direction-plays", svg_06_directions),
    ("06-ios-launch", svg_06_ios),
    ("07-ai-coding-discipline", svg_07_coding),
    ("07-agent-runtime", svg_07_runtime),
    ("07-launch-sop", svg_07_sop),
    ("08-channel-relay", svg_08_channel),
    ("08-brand-teardown", svg_08_brand),
    ("08-paid-funnel", svg_08_ads),
    ("09-pricing-models", svg_09_pricing),
    ("09-ltv-retention", svg_09_ltv),
    ("09-ops-automation", svg_09_ops),
    ("10-case-library", svg_10_cases),
    ("10-case-pool", svg_10_pool),
    ("11-toolbox", svg_11_toolbox),
    ("11-source-boundary", svg_11_source),
    ("12-build-flow", svg_build_flow),
]


def main():
    SVG_DIR.mkdir(parents=True, exist_ok=True)
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    for name, fn in IMAGES:
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900">'
            + DEFS + HEAD + fn() + "</svg>"
        )
        (SVG_DIR / f"{name}.svg").write_text(svg, encoding="utf-8")
        subprocess.run(
            ["rsvg-convert", "-w", "1600", "-h", "900", str(SVG_DIR / f"{name}.svg"), "-o", str(IMG_DIR / f"{name}.png")],
            check=True,
        )
        print(f"generated {name}.svg + .png")


if __name__ == "__main__":
    main()
