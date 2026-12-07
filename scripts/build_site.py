#!/usr/bin/env python3
"""Multi-Knowledge-Base Static HTML Publisher.

Scans ./kbs/<slug>/ directories and generates a self-contained static site
in ./publish/ with:
  - ./publish/index.html              (Global hub listing all knowledge bases)
  - ./publish/<slug>/index.html       (Independent entry page for each KB)
  - ./publish/<slug>/<doc>.html       (Rendered reading pages per document)

Works identically over file:// (double-click in Finder) and GitHub Pages.
"""

from __future__ import annotations

import html
import json
import re
import shutil
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parent.parent
KBS_DIR = ROOT / "kbs"
PUBLISH_DIR = ROOT / "publish"
ANALYTICS_FILE = ROOT / "analytics.json"

EXCLUDED_DIRS = {".git", "assets", "node_modules", "__pycache__"}
DOC_ORDER = ["理论框架", "执行清单", "实验模板", "案例库"]

DEFAULT_SECTION_META = {
    "总览": {"label": "总览地图", "desc": "全局路线图、使用指南与核心工作流"},
    "00-核心框架": {"label": "00 · 核心框架", "desc": "建立轻资产思维与精益创业底层认知"},
    "01-需求验证": {"label": "01 · 需求验证", "desc": "确认用户真痛点，避免做没人要的产品"},
    "02-市场测试": {"label": "02 · 市场测试", "desc": "低成本验证市场规模、定价策略与渠道"},
    "03-营销获客": {"label": "03 · 营销获客", "desc": "跨过 PMF 阈值，构建小团队自增长引擎"},
    "04-运营体系": {"label": "04 · 运营体系", "desc": "SOP 流程化、自动化与 AARRR 复利增长"},
    "工具箱": {"label": "工具箱", "desc": "PMF 体检、转向信号与核心决策清单"},
    "资源库": {"label": "资源库", "desc": "精选必读书单与低成本实战工具清单"},
}


@dataclass
class DocEntry:
    kb_slug: str
    rel_md: Path
    rel_html: Path
    section: str
    title: str
    subtitle: str
    word_count: int
    read_minutes: int
    raw_text: str
    toc: List[Tuple[int, str, str]] = field(default_factory=list)
    html_body: str = ""
    plain_text: str = ""
    has_tasks: bool = False


@dataclass
class KnowledgeBase:
    slug: str
    path: Path
    title: str
    subtitle: str
    order: int
    cover: Optional[str]
    stages: List[Dict[str, str]]
    section_meta: Dict[str, Dict[str, str]]
    sections: List[str]
    docs: List[DocEntry]
    docs_by_sec: Dict[str, List[DocEntry]]


def extract_title_and_subtitle(text: str, fallback: str) -> Tuple[str, str]:
    title = fallback
    subtitle = ""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        s = line.strip()
        if s.startswith("# "):
            title = s[2:].strip()
            for j in range(i + 1, min(i + 6, len(lines))):
                nxt = lines[j].strip()
                if nxt.startswith("> "):
                    subtitle = re.sub(r"\*\*(.+?)\*\*", r"\1", nxt[2:].strip())
                    break
                if nxt and not nxt.startswith("!["):
                    break
            break
    return title, subtitle


def extract_first_image(text: str) -> Optional[str]:
    m = re.search(r"!\[[^\]]*\]\(([^)]+)\)", text)
    return m.group(1).strip() if m else None


def estimate_reading(text: str) -> Tuple[int, int]:
    cjk = len(re.findall(r"[\u4e00-\u9fff]", text))
    ascii_words = len(re.findall(r"[A-Za-z0-9_]+", text))
    total = cjk + ascii_words
    minutes = max(1, round(total / 420))
    return total, minutes


def slugify_heading(text: str, used: Dict[str, int]) -> str:
    clean = re.sub(r"[`*_~]", "", text).strip().lower()
    clean = re.sub(r"[^\w\u4e00-\u9fff\- ]+", "", clean)
    clean = re.sub(r"\s+", "-", clean).strip("-") or "section"
    if clean in used:
        used[clean] += 1
        return f"{clean}-{used[clean]}"
    used[clean] = 0
    return clean


def strip_md_inline(text: str) -> str:
    text = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[`*_~]+", "", text)
    return text.strip()


def discover_kb_docs(kb_dir: Path) -> Tuple[List[Path], List[str]]:
    docs: List[Path] = []
    for p in kb_dir.rglob("*.md"):
        rel = p.relative_to(kb_dir)
        if any(part.startswith(".") or part in EXCLUDED_DIRS for part in rel.parts):
            continue
        docs.append(rel)

    raw_sections = sorted(
        {("总览" if len(d.parts) == 1 else d.parts[0]) for d in docs},
        key=lambda s: (0 if s == "总览" else 1, s),
    )

    def sort_key(rel: Path) -> Tuple[int, int, str]:
        sec = "总览" if len(rel.parts) == 1 else rel.parts[0]
        sec_idx = raw_sections.index(sec)
        stem = rel.stem
        if rel.name == "README.md":
            doc_idx = -1
        elif stem in DOC_ORDER:
            doc_idx = DOC_ORDER.index(stem)
        else:
            doc_idx = 50
        return (sec_idx, doc_idx, rel.as_posix())

    return sorted(docs, key=sort_key), raw_sections


class MarkdownRenderer:
    """GFM-compatible Markdown renderer."""

    def __init__(self, kb_slug: str, current_md: Path, all_md_map: Dict[str, Path]) -> None:
        self.kb_slug = kb_slug
        self.current_md = current_md
        self.all_md_map = all_md_map
        self.toc: List[Tuple[int, str, str]] = []
        self.used_ids: Dict[str, int] = {}
        self.task_counter = 0

    def kb_rel_prefix(self) -> str:
        depth = len(self.current_md.parts) - 1
        return "../" * depth if depth > 0 else ""

    def resolve_href(self, url: str) -> str:
        if url.startswith(("http://", "https://", "mailto:", "#")):
            return url
        if url.endswith(".md") or ".md#" in url:
            if "#" in url:
                path_part, frag = url.split("#", 1)
                return f"{path_part[:-3]}.html#{frag}"
            return f"{url[:-3]}.html"
        return url

    def render_inline(self, text: str) -> str:
        code_spans: List[str] = []

        def repl_code(m: re.Match[str]) -> str:
            raw = m.group(1)
            escaped = html.escape(raw)
            norm = raw.strip().lstrip("./")
            if norm in self.all_md_map:
                target_html = self.all_md_map[norm].with_suffix(".html").as_posix()
                href = f"{self.kb_rel_prefix()}{target_html}"
                code_spans.append(
                    f'<a class="inline-doc-link" href="{html.escape(href)}"><code>{escaped}</code></a>'
                )
            else:
                code_spans.append(f"<code>{escaped}</code>")
            return f"\x00CODE{len(code_spans) - 1}\x00"

        text = re.sub(r"`([^`]+)`", repl_code, text)

        img_spans: List[str] = []

        def repl_img(m: re.Match[str]) -> str:
            alt = html.escape(m.group(1).strip())
            src = m.group(2).strip()
            img_spans.append(
                f'<figure class="doc-figure">'
                f'<img src="{html.escape(src)}" alt="{alt}" loading="lazy" class="zoomable-img">'
                f"{f'<figcaption>{alt}</figcaption>' if alt else ''}"
                f"</figure>"
            )
            return f"\x00IMG{len(img_spans) - 1}\x00"

        text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", repl_img, text)

        link_spans: List[str] = []

        def repl_link(m: re.Match[str]) -> str:
            label = html.escape(m.group(1))
            href = html.escape(self.resolve_href(m.group(2).strip()))
            ext = ' target="_blank" rel="noopener"' if href.startswith(("http://", "https://")) else ""
            link_spans.append(f'<a href="{href}"{ext}>{label}</a>')
            return f"\x00LINK{len(link_spans) - 1}\x00"

        text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, text)

        text = html.escape(text)
        text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
        text = re.sub(r"__(.+?)__", r"<strong>\1</strong>", text)
        text = re.sub(r"(?<!\*)\*([^*\n]+?)\*(?!\*)", r"<em>\1</em>", text)
        text = re.sub(r"~~(.+?)~~", r"<del>\1</del>", text)

        for idx, val in enumerate(link_spans):
            text = text.replace(f"\x00LINK{idx}\x00", val)
        for idx, val in enumerate(img_spans):
            text = text.replace(f"\x00IMG{idx}\x00", val)
        for idx, val in enumerate(code_spans):
            text = text.replace(f"\x00CODE{idx}\x00", val)
        return text

    @staticmethod
    def is_table_sep(line: str) -> bool:
        s = line.strip()
        if "|" not in s:
            return False
        cells = [c.strip() for c in s.strip("|").split("|")]
        return all(bool(re.match(r"^:?-{2,}:?$", c)) for c in cells if c or len(cells) > 1) and len(cells) >= 1

    @staticmethod
    def split_table_row(line: str) -> List[str]:
        s = line.strip()
        if s.startswith("|"):
            s = s[1:]
        if s.endswith("|"):
            s = s[:-1]
        return [c.strip() for c in s.split("|")]

    @staticmethod
    def is_hr(stripped: str) -> bool:
        no_ws = stripped.replace(" ", "").replace("\t", "")
        return len(no_ws) >= 3 and len(set(no_ws)) == 1 and no_ws[0] in "-*_"

    def render_blocks(self, lines: List[str]) -> str:
        out: List[str] = []
        i = 0
        n = len(lines)

        while i < n:
            line = lines[i]
            stripped = line.strip()

            if not stripped:
                i += 1
                continue

            if stripped.startswith("```"):
                lang = stripped[3:].strip()
                i += 1
                code_lines: List[str] = []
                while i < n and not lines[i].strip().startswith("```"):
                    code_lines.append(lines[i])
                    i += 1
                if i < n:
                    i += 1
                raw_code = "\n".join(code_lines)
                is_diagram = any(ch in raw_code for ch in ("┌", "└", "├", "│", "─", "↓", "→")) and lang != "markdown"
                cls = "code-block is-diagram" if is_diagram else "code-block"
                label = "流程图 / 结构图" if is_diagram else (lang.upper() if lang else "模板 / 示例")
                out.append(
                    f'<div class="{cls}">'
                    f'<div class="code-header">'
                    f'<span class="code-lang">{html.escape(label)}</span>'
                    f'<button type="button" class="copy-btn" data-copy>复制</button>'
                    f"</div>"
                    f"<pre><code>{html.escape(raw_code)}</code></pre>"
                    f"</div>"
                )
                continue

            if self.is_hr(stripped):
                out.append("<hr>")
                i += 1
                continue

            hm = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
            if hm:
                level = len(hm.group(1))
                raw_h = hm.group(2)
                hid = slugify_heading(raw_h, self.used_ids)
                if level in (2, 3):
                    self.toc.append((level, strip_md_inline(raw_h), hid))
                out.append(
                    f'<h{level} id="{hid}">'
                    f'<a class="heading-anchor" href="#{hid}" aria-label="段落链接">#</a>'
                    f"{self.render_inline(raw_h)}"
                    f"</h{level}>"
                )
                i += 1
                continue

            if stripped.startswith(">"):
                q_lines: List[str] = []
                while i < n and (
                    lines[i].strip().startswith(">")
                    or (
                        lines[i].strip()
                        and q_lines
                        and not lines[i].strip().startswith(("#", "```", "-", "*"))
                        and not re.match(r"^\d+\.", lines[i].strip())
                    )
                ):
                    ql = lines[i].strip()
                    if ql.startswith(">"):
                        ql = ql[1:].lstrip()
                    q_lines.append(ql)
                    i += 1
                inner = "<br>".join(self.render_inline(q) for q in q_lines if q)
                out.append(f"<blockquote><p>{inner}</p></blockquote>")
                continue

            if "|" in line and i + 1 < n and self.is_table_sep(lines[i + 1]):
                headers = self.split_table_row(line)
                sep_cells = self.split_table_row(lines[i + 1])
                aligns: List[str] = []
                for sc in sep_cells:
                    if sc.startswith(":") and sc.endswith(":"):
                        aligns.append("center")
                    elif sc.endswith(":"):
                        aligns.append("right")
                    else:
                        aligns.append("left")
                i += 2
                rows: List[List[str]] = []
                while i < n and lines[i].strip() and "|" in lines[i]:
                    rows.append(self.split_table_row(lines[i]))
                    i += 1
                thead = "".join(
                    f'<th style="text-align:{aligns[idx] if idx < len(aligns) else "left"}">{self.render_inline(cell)}</th>'
                    for idx, cell in enumerate(headers)
                )
                tbody_rows = []
                for r in rows:
                    tds = "".join(
                        f'<td style="text-align:{aligns[idx] if idx < len(aligns) else "left"}">{self.render_inline(r[idx] if idx < len(r) else "")}</td>'
                        for idx in range(len(headers))
                    )
                    tbody_rows.append(f"<tr>{tds}</tr>")
                out.append(
                    f'<div class="table-wrap"><table><thead><tr>{thead}</tr></thead>'
                    f'<tbody>{"".join(tbody_rows)}</tbody></table></div>'
                )
                continue

            if re.match(r"^(\s*)([-*+]|\d+\.)\s+", line):
                list_html, i = self.parse_list(lines, i)
                out.append(list_html)
                continue

            if re.match(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$", stripped):
                out.append(self.render_inline(stripped))
                i += 1
                continue

            para_lines: List[str] = []
            while i < n:
                cur = lines[i]
                cs = cur.strip()
                if (
                    not cs
                    or cs.startswith(("```", ">"))
                    or bool(re.match(r"^#{1,6}\s+", cur))
                    or self.is_hr(cs)
                    or bool(re.match(r"^(\s*)([-*+]|\d+\.)\s+", cur))
                    or ("|" in cur and i + 1 < n and self.is_table_sep(lines[i + 1]))
                ):
                    if not para_lines:
                        para_lines.append(cs)
                        i += 1
                    break
                para_lines.append(cs)
                i += 1
            joined = " ".join(self.render_inline(p) for p in para_lines)
            out.append(f"<p>{joined}</p>")

        return "\n".join(out)

    def parse_list(self, lines: List[str], start: int) -> Tuple[str, int]:
        n = len(lines)
        first_m = re.match(r"^(\s*)([-*+]|\d+\.)\s+(.*)$", lines[start])
        assert first_m is not None
        base_indent = len(first_m.group(1))
        is_ordered = first_m.group(2).endswith(".")
        tag = "ol" if is_ordered else "ul"
        items: List[str] = []
        has_task = False
        i = start

        while i < n:
            cur = lines[i]
            if not cur.strip():
                k = i + 1
                while k < n and not lines[k].strip():
                    k += 1
                if k < n and re.match(r"^(\s*)([-*+]|\d+\.)\s+", lines[k]):
                    nm = re.match(r"^(\s*)([-*+]|\d+\.)\s+", lines[k])
                    if nm and len(nm.group(1)) >= base_indent:
                        i = k
                        continue
                break

            m = re.match(r"^(\s*)([-*+]|\d+\.)\s+(.*)$", cur)
            if not m:
                break
            indent = len(m.group(1))
            cur_ordered = m.group(2).endswith(".")
            if indent < base_indent or (indent == base_indent and cur_ordered != is_ordered):
                break
            if indent > base_indent:
                sub_html, i = self.parse_list(lines, i)
                if items:
                    items[-1] = items[-1][:-5] + sub_html + "</li>"
                else:
                    items.append(f"<li>{sub_html}</li>")
                continue

            content = m.group(3).strip()
            i += 1
            cont_lines: List[str] = []
            while i < n and lines[i].strip():
                nxt = lines[i]
                if re.match(r"^(\s*)([-*+]|\d+\.)\s+", nxt):
                    break
                if nxt.startswith("  ") and not nxt.strip().startswith("```"):
                    cont_lines.append(nxt.strip())
                    i += 1
                else:
                    break

            task_m = re.match(r"^\[( |x|X)\]\s+(.*)$", content)
            if task_m:
                has_task = True
                checked = task_m.group(1).lower() == "x"
                self.task_counter += 1
                tid = f"{self.kb_slug}/{self.current_md.as_posix()}::task-{self.task_counter}"
                body_text = self.render_inline(task_m.group(2))
                if cont_lines:
                    body_text += "<br>" + "<br>".join(self.render_inline(c) for c in cont_lines)
                checked_attr = " checked" if checked else ""
                items.append(
                    f'<li class="task-item">'
                    f'<label class="task-label">'
                    f'<input type="checkbox" class="task-check" data-task-id="{html.escape(tid)}"{checked_attr}>'
                    f'<span class="task-text">{body_text}</span>'
                    f"</label></li>"
                )
            else:
                body_text = self.render_inline(content)
                if cont_lines:
                    body_text += "<br>" + "<br>".join(self.render_inline(c) for c in cont_lines)
                items.append(f"<li>{body_text}</li>")

        cls = ' class="task-list"' if has_task else ""
        return f"<{tag}{cls}>\n" + "\n".join(items) + f"\n</{tag}>", i


def render_css() -> str:
    return """/* 多知识库静态发布站点样式 */
:root {
  --bg: #FAF8F5;
  --surface: #FFFFFF;
  --surface-muted: #F1F5F9;
  --surface-tint: #F0FDFA;
  --border: #E2E8F0;
  --text: #0F172A;
  --text-secondary: #334155;
  --text-muted: #64748B;
  --accent: #0D9488;
  --accent-strong: #0F766E;
  --accent-warm: #EA580C;
  --code-bg: #F8FAFC;
  --code-header: #EEF2F6;
  --shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.06);
  --shadow-md: 0 8px 24px rgba(15, 23, 42, 0.08);
  --font-sans: "PingFang SC", "Hiragino Sans GB", "Noto Sans SC", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  --font-mono: "SF Mono", "JetBrains Mono", Menlo, Monaco, Consolas, monospace;
  --text-heading: 1.5rem;
  --text-body: 1rem;
  --text-sm: 0.875rem;
  --header-h: 60px;
}

[data-theme="paper"] {
  --bg: #F4EFE6;
  --surface: #FBF8F1;
  --surface-muted: #ECE5D8;
  --surface-tint: #E9F3EF;
  --border: #DFD6C7;
  --text: #1F2421;
  --text-secondary: #3D433F;
  --text-muted: #6C6960;
  --code-bg: #F2ECE0;
  --code-header: #E7DFD0;
}

[data-theme="dark"] {
  --bg: #0B1120;
  --surface: #111827;
  --surface-muted: #1E293B;
  --surface-tint: #0F2928;
  --border: #1F2937;
  --text: #F1F5F9;
  --text-secondary: #CBD5E1;
  --text-muted: #94A3B8;
  --accent: #2DD4BF;
  --accent-strong: #5EEAD4;
  --accent-warm: #FB923C;
  --code-bg: #0F172A;
  --code-header: #1E293B;
  --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.3);
  --shadow-md: 0 8px 24px rgba(0, 0, 0, 0.45);
}

*, *::before, *::after { box-sizing: border-box; }
html { scroll-behavior: smooth; scroll-padding-top: calc(var(--header-h) + 20px); }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: var(--font-sans);
  font-size: var(--text-body);
  line-height: 1.75;
  -webkit-font-smoothing: antialiased;
}
a { color: var(--accent-strong); text-decoration: none; }
a:hover { text-decoration: underline; }

/* Top Header */
.topbar {
  position: sticky;
  top: 0;
  z-index: 40;
  height: var(--header-h);
  background: color-mix(in srgb, var(--surface) 88%, transparent);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
  gap: 16px;
}
.topbar-left { display: flex; align-items: center; gap: 12px; min-width: 0; }
.hub-back-link {
  font-size: var(--text-sm);
  color: var(--text-muted);
  padding: 4px 10px;
  border-radius: 8px;
  border: 1px solid var(--border);
  white-space: nowrap;
  transition: border-color 150ms ease, color 150ms ease;
}
.hub-back-link:hover { border-color: var(--accent); color: var(--accent-strong); text-decoration: none; }
.brand {
  display: flex;
  align-items: center;
  gap: 10px;
  color: var(--text);
  font-weight: 700;
  font-size: 1.05rem;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.brand:hover { text-decoration: none; }
.brand-dot {
  width: 10px; height: 10px; border-radius: 50%;
  background: linear-gradient(135deg, var(--accent), var(--accent-warm));
  flex-shrink: 0;
}
.menu-btn {
  display: none;
  background: transparent;
  border: 1px solid var(--border);
  color: var(--text);
  border-radius: 8px;
  padding: 6px 10px;
  font-size: var(--text-sm);
  cursor: pointer;
}
.topbar-actions { display: flex; align-items: center; gap: 10px; flex-shrink: 0; }
.search-trigger {
  display: flex;
  align-items: center;
  gap: 10px;
  background: var(--surface-muted);
  border: 1px solid var(--border);
  color: var(--text-muted);
  border-radius: 10px;
  padding: 6px 12px;
  font-size: var(--text-sm);
  cursor: pointer;
  transition: border-color 160ms ease, color 160ms ease;
}
.search-trigger:hover { border-color: var(--accent); color: var(--text); }
.kbd {
  font-family: var(--font-mono);
  font-size: 0.75rem;
  padding: 1px 6px;
  border-radius: 5px;
  background: var(--surface);
  border: 1px solid var(--border);
}
.theme-segment {
  display: inline-flex;
  background: var(--surface-muted);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 2px;
}
.theme-btn {
  border: none;
  background: transparent;
  color: var(--text-muted);
  font-family: var(--font-sans);
  font-size: 0.8125rem;
  padding: 4px 10px;
  border-radius: 8px;
  cursor: pointer;
  transition: background-color 160ms ease, color 160ms ease;
}
.theme-btn.active {
  background: var(--surface);
  color: var(--text);
  font-weight: 600;
  box-shadow: var(--shadow-sm);
}

/* Global Hub Container */
.hub-main {
  max-width: 1180px;
  margin: 0 auto;
  padding: 36px 24px 72px;
}
.hub-head {
  padding-bottom: 24px;
  border-bottom: 1px solid var(--border);
  margin-bottom: 28px;
}
.hub-head h1 {
  font-size: clamp(1.9rem, 3.2vw, 2.5rem);
  letter-spacing: -0.02em;
  margin: 0 0 8px;
}
.hub-lead { color: var(--text-muted); margin: 0; font-size: 1.02rem; }
.kb-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
  gap: 22px;
  margin-bottom: 44px;
}
.kb-card {
  display: flex;
  flex-direction: column;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 18px;
  overflow: hidden;
  box-shadow: var(--shadow-sm);
  transition: border-color 180ms ease, transform 180ms ease, box-shadow 180ms ease;
}
.kb-card:hover {
  border-color: var(--accent);
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
  text-decoration: none;
}
.kb-cover {
  aspect-ratio: 16 / 9;
  background: var(--surface-muted);
  border-bottom: 1px solid var(--border);
  overflow: hidden;
}
.kb-cover img { width: 100%; height: 100%; object-fit: cover; display: block; }
.kb-card-body { padding: 20px 22px 22px; flex: 1; display: flex; flex-direction: column; }
.kb-card-title { font-size: 1.25rem; font-weight: 700; color: var(--text); margin: 0 0 8px; }
.kb-card-desc { font-size: var(--text-sm); color: var(--text-secondary); margin: 0 0 18px; flex: 1; }
.kb-card-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 12px;
  border-top: 1px solid var(--border);
  font-size: var(--text-sm);
  color: var(--text-muted);
  font-variant-numeric: tabular-nums;
}
.kb-enter { color: var(--accent-strong); font-weight: 600; }

/* 3-Column KB Layout */
.layout {
  max-width: 1460px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: 270px minmax(0, 1fr) 230px;
  gap: 28px;
  padding: 24px 24px 64px;
}

.sidebar {
  position: sticky;
  top: calc(var(--header-h) + 20px);
  max-height: calc(100vh - var(--header-h) - 40px);
  overflow-y: auto;
  padding-right: 8px;
}
.nav-group { margin-bottom: 18px; }
.nav-group-title {
  font-size: 0.8125rem;
  font-weight: 700;
  color: var(--text-muted);
  padding: 4px 10px;
  margin-bottom: 4px;
}
.nav-list { list-style: none; margin: 0; padding: 0; }
.nav-link {
  display: block;
  padding: 6px 10px;
  border-radius: 8px;
  font-size: var(--text-sm);
  line-height: 1.45;
  color: var(--text-secondary);
  border-left: 2px solid transparent;
  transition: background-color 150ms ease, color 150ms ease;
}
.nav-link:hover { background: var(--surface-muted); color: var(--text); text-decoration: none; }
.nav-link.active {
  background: var(--surface-tint);
  color: var(--accent-strong);
  font-weight: 600;
  border-left-color: var(--accent);
}

.main-col { min-width: 0; }
.article-sheet {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 18px;
  padding: 36px 44px 48px;
  box-shadow: var(--shadow-sm);
}
.doc-meta-line {
  font-size: var(--text-sm);
  color: var(--text-muted);
  margin-bottom: 12px;
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
}
.doc-meta-sep { opacity: 0.45; }

.article-body { max-width: 72ch; }
.article-body h1 {
  font-size: clamp(1.75rem, 2.6vw, 2.25rem);
  line-height: 1.25;
  letter-spacing: -0.02em;
  margin: 0 0 16px;
  color: var(--text);
}
.article-body h2 {
  font-size: var(--text-heading);
  line-height: 1.35;
  margin: 40px 0 14px;
  padding-bottom: 8px;
  border-bottom: 1px solid var(--border);
  position: relative;
}
.article-body h3 {
  font-size: 1.15rem;
  font-weight: 700;
  line-height: 1.45;
  margin: 26px 0 10px;
  position: relative;
}
.article-body h4, .article-body h5 {
  font-size: var(--text-body);
  font-weight: 700;
  margin: 20px 0 8px;
}
.heading-anchor {
  position: absolute;
  left: -20px;
  color: var(--text-muted);
  opacity: 0;
  font-weight: 400;
  transition: opacity 150ms ease;
}
.article-body h2:hover .heading-anchor,
.article-body h3:hover .heading-anchor { opacity: 0.7; text-decoration: none; }

.article-body p { margin: 0 0 14px; color: var(--text-secondary); }
.article-body ul, .article-body ol {
  margin: 0 0 16px;
  padding-left: 22px;
  color: var(--text-secondary);
}
.article-body li { margin-bottom: 6px; }
.article-body blockquote {
  margin: 16px 0 20px;
  padding: 12px 18px;
  border-left: 3px solid var(--accent);
  background: var(--surface-tint);
  border-radius: 0 10px 10px 0;
}
.article-body blockquote p { margin: 0; color: var(--text); font-weight: 500; }
.article-body hr { border: none; border-top: 1px solid var(--border); margin: 28px 0; }
.article-body code {
  font-family: var(--font-mono);
  font-size: 0.875em;
  background: var(--surface-muted);
  padding: 2px 6px;
  border-radius: 5px;
  color: var(--text);
}
.inline-doc-link code {
  color: var(--accent-strong);
  border: 1px solid color-mix(in srgb, var(--accent) 30%, transparent);
}
.inline-doc-link:hover code { background: var(--surface-tint); }

.doc-figure {
  margin: 20px 0 28px;
  border-radius: 14px;
  overflow: hidden;
  border: 1px solid var(--border);
  background: var(--surface-muted);
}
.doc-figure img { display: block; width: 100%; height: auto; cursor: zoom-in; }
.doc-figure figcaption {
  padding: 8px 14px;
  font-size: 0.8125rem;
  color: var(--text-muted);
  border-top: 1px solid var(--border);
  background: var(--surface);
}

.table-wrap {
  width: 100%;
  overflow-x: auto;
  margin: 18px 0 22px;
  border: 1px solid var(--border);
  border-radius: 12px;
}
table { width: 100%; border-collapse: collapse; font-size: var(--text-sm); }
th, td { padding: 10px 14px; border-bottom: 1px solid var(--border); vertical-align: top; }
thead th { background: var(--surface-muted); color: var(--text); font-weight: 600; }
tbody tr:last-child td { border-bottom: none; }
tbody tr:hover { background: color-mix(in srgb, var(--surface-muted) 45%, transparent); }

.code-block {
  margin: 18px 0 22px;
  border: 1px solid var(--border);
  border-radius: 12px;
  overflow: hidden;
  background: var(--code-bg);
}
.code-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 7px 14px;
  background: var(--code-header);
  border-bottom: 1px solid var(--border);
}
.code-lang { font-size: 0.78rem; font-weight: 600; color: var(--text-muted); }
.copy-btn {
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--text-secondary);
  font-family: var(--font-sans);
  font-size: 0.78rem;
  padding: 3px 10px;
  border-radius: 6px;
  cursor: pointer;
  transition: border-color 140ms ease, color 140ms ease;
}
.copy-btn:hover { border-color: var(--accent); color: var(--accent-strong); }
.code-block pre {
  margin: 0;
  padding: 16px;
  overflow-x: auto;
  font-family: var(--font-mono);
  font-size: 0.875rem;
  line-height: 1.6;
}
.code-block pre code { background: transparent; padding: 0; font-size: inherit; }
.code-block.is-diagram pre { background: var(--surface-tint); color: var(--text); }

.task-toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 14px;
  margin-bottom: 20px;
  background: var(--surface-tint);
  border: 1px solid var(--border);
  border-radius: 10px;
  font-size: var(--text-sm);
}
.task-reset-btn {
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--text-secondary);
  padding: 4px 10px;
  border-radius: 7px;
  font-size: 0.8125rem;
  cursor: pointer;
}
.task-list { list-style: none; padding-left: 4px !important; }
.task-item { margin-bottom: 8px; }
.task-label { display: flex; align-items: flex-start; gap: 10px; cursor: pointer; }
.task-check {
  margin-top: 5px;
  width: 16px;
  height: 16px;
  accent-color: var(--accent);
  cursor: pointer;
  flex-shrink: 0;
}
.task-check:checked + .task-text { text-decoration: line-through; color: var(--text-muted); }

.doc-pager {
  margin-top: 40px;
  padding-top: 24px;
  border-top: 1px solid var(--border);
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}
.pager-link {
  display: block;
  padding: 14px 18px;
  border: 1px solid var(--border);
  border-radius: 12px;
  background: var(--bg);
  transition: border-color 160ms ease, transform 160ms ease;
}
.pager-link:hover { border-color: var(--accent); text-decoration: none; transform: translateY(-1px); }
.pager-link.next { text-align: right; }
.pager-dir { font-size: 0.8125rem; color: var(--text-muted); display: block; }
.pager-title { font-weight: 600; color: var(--text); }

.toc-col {
  position: sticky;
  top: calc(var(--header-h) + 20px);
  max-height: calc(100vh - var(--header-h) - 40px);
  overflow-y: auto;
}
.toc-title { font-size: 0.8125rem; font-weight: 700; color: var(--text-muted); margin-bottom: 10px; }
.toc-list { list-style: none; margin: 0; padding: 0; border-left: 1px solid var(--border); }
.toc-item a {
  display: block;
  padding: 4px 0 4px 12px;
  font-size: 0.8125rem;
  color: var(--text-muted);
  border-left: 2px solid transparent;
  margin-left: -1px;
}
.toc-item.lvl-3 a { padding-left: 24px; }
.toc-item a:hover, .toc-item a.active {
  color: var(--accent-strong);
  border-left-color: var(--accent);
  text-decoration: none;
}

.portal-header { margin-bottom: 24px; }
.portal-header h1 {
  font-size: clamp(1.85rem, 3vw, 2.45rem);
  letter-spacing: -0.02em;
  margin: 0 0 8px;
}
.portal-lead { font-size: 1.05rem; color: var(--text-muted); margin: 0 0 20px; }
.stage-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
  margin: 20px 0 32px;
}
.stage-card {
  display: block;
  padding: 18px 20px;
  border: 1px solid var(--border);
  border-radius: 14px;
  background: var(--bg);
  transition: border-color 160ms ease, transform 160ms ease;
}
.stage-card:hover { border-color: var(--accent); text-decoration: none; transform: translateY(-2px); }
.stage-card-meta { font-size: 0.8125rem; color: var(--accent-strong); font-weight: 600; }
.stage-card-title { font-size: 1.15rem; font-weight: 700; color: var(--text); margin: 4px 0; }
.stage-card-desc { font-size: var(--text-sm); color: var(--text-muted); margin: 0; }

.dir-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
  margin-top: 20px;
}
.dir-block { padding-top: 14px; border-top: 1px solid var(--border); }
.dir-block h3 { margin: 0 0 4px; font-size: 1.05rem; }
.dir-block-desc { font-size: 0.8125rem; color: var(--text-muted); margin: 0 0 10px; }
.dir-links { list-style: none; margin: 0; padding: 0; }
.dir-links li { margin-bottom: 6px; }
.dir-links a {
  display: flex;
  justify-content: space-between;
  font-size: var(--text-sm);
  color: var(--text-secondary);
  padding: 4px 0;
}
.dir-links a:hover { color: var(--accent-strong); }
.dir-time { color: var(--text-muted); font-size: 0.8125rem; font-variant-numeric: tabular-nums; }

.modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: 80;
  background: rgba(15, 23, 42, 0.52);
  backdrop-filter: blur(4px);
  display: none;
  align-items: flex-start;
  justify-content: center;
  padding-top: 10vh;
}
.modal-backdrop.open { display: flex; }
.search-modal {
  width: min(640px, 92vw);
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 16px;
  box-shadow: var(--shadow-md);
  overflow: hidden;
}
.search-input-wrap {
  display: flex;
  align-items: center;
  padding: 14px 18px;
  border-bottom: 1px solid var(--border);
  gap: 10px;
}
.search-input {
  flex: 1;
  border: none;
  outline: none;
  background: transparent;
  color: var(--text);
  font-family: var(--font-sans);
  font-size: 1rem;
}
.search-results { max-height: 56vh; overflow-y: auto; padding: 8px; }
.search-item { display: block; padding: 10px 14px; border-radius: 10px; color: var(--text); }
.search-item:hover { background: var(--surface-muted); text-decoration: none; }
.search-item-title { font-weight: 600; font-size: 0.95rem; }
.search-item-sec { font-size: 0.78rem; color: var(--accent-strong); margin-left: 8px; }
.search-item-snippet { font-size: 0.82rem; color: var(--text-muted); margin-top: 3px; }
.search-empty { padding: 24px; text-align: center; color: var(--text-muted); font-size: var(--text-sm); }

/* Analytics Modal */
.stats-modal {
  width: min(720px, 94vw);
  max-height: 82vh;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 16px;
  box-shadow: var(--shadow-md);
  display: flex;
  flex-direction: column;
  overflow: hidden;
}
.stats-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 22px;
  border-bottom: 1px solid var(--border);
}
.stats-header h2 { margin: 0; font-size: 1.1rem; }
.stats-close {
  border: 1px solid var(--border);
  background: transparent;
  color: var(--text-muted);
  border-radius: 8px;
  padding: 4px 10px;
  font-size: 0.8125rem;
  cursor: pointer;
}
.stats-body {
  padding: 20px 22px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 20px;
}
.stats-kpi-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 12px;
}
.stats-kpi {
  padding: 12px 14px;
  border: 1px solid var(--border);
  border-radius: 12px;
  background: var(--bg);
}
.stats-kpi-val {
  font-size: 1.35rem;
  font-weight: 700;
  color: var(--text);
  font-variant-numeric: tabular-nums;
  line-height: 1.25;
}
.stats-kpi-label { font-size: 0.8125rem; color: var(--text-muted); margin-top: 4px; }
.stats-section h3 { margin: 0 0 10px; font-size: 0.95rem; color: var(--text); }
.stats-progress-list { display: flex; flex-direction: column; gap: 10px; }
.stats-bar-row { display: flex; flex-direction: column; gap: 4px; font-size: var(--text-sm); }
.stats-bar-top { display: flex; justify-content: space-between; color: var(--text-secondary); font-variant-numeric: tabular-nums; }
.stats-bar-track { height: 8px; border-radius: 999px; background: var(--surface-muted); overflow: hidden; }
.stats-bar-fill { height: 100%; background: var(--accent); border-radius: 999px; transition: width 220ms ease; }
.stats-recent-list { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 6px; }
.stats-recent-list a {
  display: flex;
  justify-content: space-between;
  gap: 12px;
  padding: 8px 12px;
  border-radius: 10px;
  background: var(--bg);
  border: 1px solid var(--border);
  font-size: var(--text-sm);
  color: var(--text-secondary);
}
.stats-recent-list a:hover { border-color: var(--accent); color: var(--text); text-decoration: none; }
.stats-recent-meta { color: var(--text-muted); font-size: 0.8125rem; white-space: nowrap; font-variant-numeric: tabular-nums; }
.stats-footer {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  padding: 14px 22px;
  border-top: 1px solid var(--border);
  background: var(--bg);
  font-size: 0.8125rem;
  color: var(--text-muted);
}
.stats-actions { display: flex; gap: 8px; }
.stats-btn {
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--text-secondary);
  border-radius: 8px;
  padding: 5px 12px;
  font-size: 0.8125rem;
  cursor: pointer;
}
.stats-btn:hover { border-color: var(--accent); color: var(--accent-strong); }

.lightbox {
  position: fixed;
  inset: 0;
  z-index: 90;
  background: rgba(15, 23, 42, 0.86);
  display: none;
  align-items: center;
  justify-content: center;
  padding: 24px;
  cursor: zoom-out;
}
.lightbox.open { display: flex; }
.lightbox img { max-width: 95vw; max-height: 92vh; border-radius: 12px; }

@media (max-width: 1120px) {
  .layout { grid-template-columns: 240px minmax(0, 1fr); }
  .toc-col { display: none; }
}
@media (max-width: 840px) {
  .layout { grid-template-columns: 1fr; padding: 14px 14px 48px; }
  .menu-btn { display: inline-flex; }
  .sidebar {
    position: fixed;
    left: 0; top: var(--header-h); bottom: 0;
    width: 280px;
    z-index: 50;
    background: var(--surface);
    border-right: 1px solid var(--border);
    padding: 18px;
    transform: translateX(-100%);
    transition: transform 200ms ease;
    max-height: none;
  }
  .sidebar.open { transform: translateX(0); }
  .article-sheet { padding: 22px 18px 32px; }
  .stage-grid, .dir-grid, .doc-pager, .kb-grid { grid-template-columns: 1fr; }
  .stats-kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .kbd { display: none; }
}
@media print {
  .topbar, .sidebar, .toc-col, .doc-pager, .task-toolbar, .copy-btn { display: none !important; }
  .layout { display: block; padding: 0; }
  .article-sheet { border: none; box-shadow: none; padding: 0; }
}
"""


def render_js() -> str:
    return """(function () {
  const root = document.documentElement;
  const savedTheme = localStorage.getItem('kb-theme') || 'light';
  root.setAttribute('data-theme', savedTheme);

  function syncThemeButtons(theme) {
    document.querySelectorAll('.theme-btn').forEach((btn) => {
      btn.classList.toggle('active', btn.dataset.themeVal === theme);
    });
  }
  syncThemeButtons(savedTheme);

  document.querySelectorAll('.theme-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      const next = btn.dataset.themeVal;
      root.setAttribute('data-theme', next);
      localStorage.setItem('kb-theme', next);
      syncThemeButtons(next);
      if (typeof trackEvent === 'function') trackEvent('kb_theme_changed', { theme: next });
    });
  });

  const menuBtn = document.getElementById('menuToggle');
  const sidebar = document.getElementById('sidebarNav');
  if (menuBtn && sidebar) {
    menuBtn.addEventListener('click', () => sidebar.classList.toggle('open'));
    sidebar.querySelectorAll('a').forEach((a) => {
      a.addEventListener('click', () => sidebar.classList.remove('open'));
    });
  }

  document.querySelectorAll('[data-copy]').forEach((btn) => {
    btn.addEventListener('click', async () => {
      const block = btn.closest('.code-block');
      const pre = block?.querySelector('pre');
      if (!pre) return;
      try {
        await navigator.clipboard.writeText(pre.innerText);
        const old = btn.textContent;
        btn.textContent = '已复制';
        setTimeout(() => { btn.textContent = old; }, 1600);
        const lang = block.querySelector('.code-lang')?.textContent || 'code';
        if (typeof trackEvent === 'function') trackEvent('kb_template_copied', { block_label: lang });
        if (typeof bumpLocalStat === 'function') bumpLocalStat('copies');
      } catch {
        btn.textContent = '请手动复制';
      }
    });
  });

  const checks = Array.from(document.querySelectorAll('.task-check'));
  const progressLabel = document.getElementById('taskProgressText');
  function updateProgress() {
    if (!progressLabel || checks.length === 0) return;
    const done = checks.filter((c) => c.checked).length;
    progressLabel.textContent = `已完成 ${done} / ${checks.length} 项`;
  }
  checks.forEach((chk) => {
    const key = 'kb-task:' + chk.dataset.taskId;
    const saved = localStorage.getItem(key);
    if (saved !== null) chk.checked = saved === '1';
    chk.addEventListener('change', () => {
      localStorage.setItem(key, chk.checked ? '1' : '0');
      updateProgress();
      const done = checks.filter((c) => c.checked).length;
      if (typeof trackEvent === 'function') {
        trackEvent('kb_checklist_toggled', { done_count: done, total_count: checks.length });
      }
    });
  });
  updateProgress();
  const resetBtn = document.getElementById('taskResetBtn');
  if (resetBtn) {
    resetBtn.addEventListener('click', () => {
      checks.forEach((chk) => {
        chk.checked = false;
        localStorage.removeItem('kb-task:' + chk.dataset.taskId);
      });
      updateProgress();
    });
  }

  const lightbox = document.getElementById('imgLightbox');
  const lightboxImg = document.getElementById('lightboxTarget');
  if (lightbox && lightboxImg) {
    document.querySelectorAll('.zoomable-img').forEach((img) => {
      img.addEventListener('click', () => {
        lightboxImg.src = img.src;
        lightboxImg.alt = img.alt;
        lightbox.classList.add('open');
      });
    });
    lightbox.addEventListener('click', () => lightbox.classList.remove('open'));
  }

  const tocLinks = Array.from(document.querySelectorAll('.toc-item a'));
  if (tocLinks.length > 0 && 'IntersectionObserver' in window) {
    const headings = tocLinks
      .map((a) => document.getElementById(a.getAttribute('href').slice(1)))
      .filter(Boolean);
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          tocLinks.forEach((l) => l.classList.remove('active'));
          const match = tocLinks.find((l) => l.getAttribute('href') === '#' + entry.target.id);
          if (match) match.classList.add('active');
        }
      });
    }, { rootMargin: '-80px 0px -70% 0px' });
    headings.forEach((h) => observer.observe(h));
  }

  const modal = document.getElementById('searchModal');
  const trigger = document.getElementById('searchTrigger');
  const input = document.getElementById('searchInput');
  const resultsEl = document.getElementById('searchResults');
  const hubPrefix = document.body.dataset.hubPrefix || '';
  const currentKb = document.body.dataset.kbSlug || '';
  const docUrl = document.body.dataset.docUrl || '';
  const docTitle = document.body.dataset.docTitle || document.title;

  function openSearch() {
    if (!modal) return;
    modal.classList.add('open');
    setTimeout(() => input && input.focus(), 40);
    renderResults('');
  }
  function closeSearch() {
    modal && modal.classList.remove('open');
  }

  let searchTimer = null;
  function renderResults(q) {
    if (!resultsEl || !window.KB_SEARCH_INDEX) return;
    const query = q.trim().toLowerCase();
    let items = window.KB_SEARCH_INDEX;
    if (currentKb && !query) {
      const scoped = items.filter((i) => i.kbSlug === currentKb);
      if (scoped.length > 0) items = scoped;
    }
    const matched = !query
      ? items.slice(0, 10)
      : window.KB_SEARCH_INDEX.filter((item) =>
          item.title.toLowerCase().includes(query) ||
          item.kbTitle.toLowerCase().includes(query) ||
          item.section.toLowerCase().includes(query) ||
          item.text.toLowerCase().includes(query)
        ).sort((a, b) => {
          const aCur = a.kbSlug === currentKb ? 0 : 1;
          const bCur = b.kbSlug === currentKb ? 0 : 1;
          return aCur - bCur;
        }).slice(0, 16);

    if (query) {
      clearTimeout(searchTimer);
      searchTimer = setTimeout(() => {
        trackEvent('kb_search_used', { query_len: query.length, result_count: matched.length });
        recordLocalSearch(q.trim());
      }, 650);
    }

    if (matched.length === 0) {
      resultsEl.innerHTML = '<div class="search-empty">未找到匹配文档，试试更换关键词（如 PMF、用户访谈、定价、留存）</div>';
      return;
    }

    resultsEl.innerHTML = matched.map((item) => {
      let snippet = item.text.slice(0, 90);
      if (query) {
        const idx = item.text.toLowerCase().indexOf(query);
        if (idx >= 0) {
          const start = Math.max(0, idx - 24);
          snippet = (start > 0 ? '...' : '') + item.text.slice(start, start + 100) + '...';
        }
      }
      return `<a class="search-item" href="${hubPrefix}${item.url}">
        <div><span class="search-item-title">${item.title}</span><span class="search-item-sec">${item.kbTitle} · ${item.section}</span></div>
        <div class="search-item-snippet">${snippet}</div>
      </a>`;
    }).join('');
  }

  if (trigger) trigger.addEventListener('click', openSearch);
  if (modal) {
    modal.addEventListener('click', (e) => {
      if (e.target === modal) closeSearch();
    });
  }
  if (input) {
    input.addEventListener('input', () => renderResults(input.value));
  }

  // -------------------------------------------------------------------------
  // Unified Analytics Engine (External Providers + Local Reading Dashboard)
  // -------------------------------------------------------------------------
  const cfg = window.KB_ANALYTICS_CONFIG || {};
  const isHttp = location.protocol === 'http:' || location.protocol === 'https:';
  const allowedHosts = Array.isArray(cfg.allowed_hosts) ? cfg.allowed_hosts : [];
  const isLocalHost = location.hostname === 'localhost' || location.hostname === '127.0.0.1';
  const allowExternal = isHttp && !isLocalHost && (allowedHosts.length === 0 || allowedHosts.includes(location.hostname));
  const activeProviders = [];

  if (allowExternal) {
    // 1. pvuv.ai (https://github.com/qiayue/pvuv.ai)
    if (cfg.pvuv && cfg.pvuv.enabled && cfg.pvuv.site_id) {
      window.pvuv = window.pvuv || function () { (window.pvuv.q = window.pvuv.q || []).push(arguments); };
      const s = document.createElement('script');
      s.defer = true;
      s.src = cfg.pvuv.script_src || 'https://pvuv.ai/f.js';
      s.setAttribute('data-site', cfg.pvuv.site_id);
      if (cfg.pvuv.api_host) s.setAttribute('data-api', cfg.pvuv.api_host);
      document.head.appendChild(s);
      activeProviders.push('pvuv.ai');
    }
    // 2. Google Analytics 4
    if (cfg.ga4 && cfg.ga4.enabled && cfg.ga4.measurement_id) {
      window.dataLayer = window.dataLayer || [];
      window.gtag = function () { window.dataLayer.push(arguments); };
      window.gtag('js', new Date());
      window.gtag('config', cfg.ga4.measurement_id);
      const s = document.createElement('script');
      s.async = true;
      s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(cfg.ga4.measurement_id);
      document.head.appendChild(s);
      activeProviders.push('GA4');
    }
    // 3. Cloudflare Web Analytics
    if (cfg.cloudflare_web_analytics && cfg.cloudflare_web_analytics.enabled && cfg.cloudflare_web_analytics.token) {
      const s = document.createElement('script');
      s.defer = true;
      s.src = 'https://static.cloudflareinsights.com/beacon.min.js';
      s.setAttribute('data-cf-beacon', JSON.stringify({ token: cfg.cloudflare_web_analytics.token }));
      document.head.appendChild(s);
      activeProviders.push('Cloudflare');
    }
    // 4. Umami
    if (cfg.umami && cfg.umami.enabled && cfg.umami.website_id) {
      const s = document.createElement('script');
      s.defer = true;
      s.src = cfg.umami.script_src || 'https://cloud.umami.is/script.js';
      s.setAttribute('data-website-id', cfg.umami.website_id);
      document.head.appendChild(s);
      activeProviders.push('Umami');
    }
    // 5. Microsoft Clarity
    if (cfg.clarity && cfg.clarity.enabled && cfg.clarity.project_id) {
      (function (c, l, a, r, i, t, y) {
        c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
        t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i;
        y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
      })(window, document, 'clarity', 'script', cfg.clarity.project_id);
      activeProviders.push('Clarity');
    }
  }

  function trackEvent(name, props) {
    if (!allowExternal) return;
    const payload = Object.assign({ kb_slug: currentKb || 'hub', doc_path: docUrl || 'index.html' }, props || {});
    try {
      if (typeof window.pvuv === 'function') window.pvuv('event', name, payload);
      if (typeof window.gtag === 'function') window.gtag('event', name, payload);
      if (window.umami && typeof window.umami.track === 'function') window.umami.track(name, payload);
      if (typeof window.clarity === 'function') window.clarity('event', name);
    } catch { /* no-op */ }
  }

  // Local Reading Analytics Store
  const STORE_KEY = 'kb-analytics:v1';
  function loadStore() {
    try {
      const raw = localStorage.getItem(STORE_KEY);
      if (raw) return JSON.parse(raw);
    } catch { /* ignore */ }
    return { docs: {}, searches: [], copies: 0, totalSeconds: 0 };
  }
  function saveStore(data) {
    try { localStorage.setItem(STORE_KEY, JSON.stringify(data)); } catch { /* ignore */ }
  }
  function bumpLocalStat(field) {
    const s = loadStore();
    s[field] = (s[field] || 0) + 1;
    saveStore(s);
  }
  function recordLocalSearch(term) {
    if (!term) return;
    const s = loadStore();
    s.searches = [{ term: term.slice(0, 40), ts: Date.now() }, ...(s.searches || []).filter((x) => x.term !== term)].slice(0, 20);
    saveStore(s);
  }

  const isDocPage = Boolean(docUrl && currentKb && !docUrl.endsWith('/index.html') && docUrl !== 'index.html');
  if (isDocPage) {
    const s = loadStore();
    const rec = s.docs[docUrl] || { title: docTitle, kbSlug: currentKb, views: 0, seconds: 0, maxDepth: 0, completed: false, lastAt: 0 };
    rec.title = docTitle;
    rec.kbSlug = currentKb;
    rec.views += 1;
    rec.lastAt = Date.now();
    s.docs[docUrl] = rec;
    saveStore(s);
    trackEvent('kb_doc_view', { doc_title: docTitle });
  }

  // Active dwell time & scroll depth tracking
  let activeSec = 0;
  let maxDepth = 0;
  const firedDepths = new Set();
  let completedFired = false;

  function flushDwell(deltaSec) {
    if (!isDocPage && !docUrl) return;
    const s = loadStore();
    s.totalSeconds = (s.totalSeconds || 0) + deltaSec;
    if (isDocPage) {
      const rec = s.docs[docUrl] || { title: docTitle, kbSlug: currentKb, views: 1, seconds: 0, maxDepth: 0, completed: false, lastAt: Date.now() };
      rec.seconds += deltaSec;
      rec.maxDepth = Math.max(rec.maxDepth || 0, maxDepth);
      if (rec.maxDepth >= 80 && rec.seconds >= 20) rec.completed = true;
      rec.lastAt = Date.now();
      s.docs[docUrl] = rec;
    }
    saveStore(s);
  }

  setInterval(() => {
    if (document.visibilityState === 'visible') {
      activeSec += 5;
      flushDwell(5);
      if (isDocPage && !completedFired && maxDepth >= 80 && activeSec >= 20) {
        completedFired = true;
        trackEvent('kb_read_complete', { active_seconds: activeSec });
      }
    }
  }, 5000);

  window.addEventListener('scroll', () => {
    const docEl = document.documentElement;
    const scrollable = docEl.scrollHeight - window.innerHeight;
    const pct = scrollable <= 0 ? 100 : Math.min(100, Math.round((window.scrollY / scrollable) * 100));
    if (pct > maxDepth) maxDepth = pct;
    [25, 50, 75, 100].forEach((m) => {
      if (pct >= m && !firedDepths.has(m)) {
        firedDepths.add(m);
        if (isDocPage) trackEvent('kb_scroll_depth', { depth: m });
      }
    });
  }, { passive: true });

  // Reading Analytics Modal UI
  const statsModal = document.getElementById('statsModal');
  const statsTrigger = document.getElementById('statsTrigger');
  const statsClose = document.getElementById('statsClose');
  const statsBody = document.getElementById('statsBody');
  const statsProviderStatus = document.getElementById('statsProviderStatus');
  const statsExportBtn = document.getElementById('statsExportBtn');
  const statsClearBtn = document.getElementById('statsClearBtn');

  function fmtDuration(sec) {
    if (sec < 60) return sec + ' 秒';
    const m = Math.floor(sec / 60);
    if (m < 60) return m + ' 分钟';
    const h = Math.floor(m / 60);
    return h + ' 小时 ' + (m % 60) + ' 分';
  }

  function renderStatsModal() {
    if (!statsBody) return;
    const s = loadStore();
    const index = Array.isArray(window.KB_SEARCH_INDEX) ? window.KB_SEARCH_INDEX : [];
    const totalDocs = index.length || 1;
    const readCount = Object.keys(s.docs || {}).length;
    const pct = Math.min(100, Math.round((readCount / totalDocs) * 100));

    let taskDone = 0;
    let taskTotal = checks.length;
    for (let i = 0; i < localStorage.length; i++) {
      const k = localStorage.key(i);
      if (k && k.startsWith('kb-task:') && localStorage.getItem(k) === '1') taskDone += 1;
    }

    // Group index by KB
    const kbMap = {};
    index.forEach((item) => {
      if (!kbMap[item.kbSlug]) kbMap[item.kbSlug] = { title: item.kbTitle, total: 0, read: 0 };
      kbMap[item.kbSlug].total += 1;
      if (s.docs && s.docs[item.url]) kbMap[item.kbSlug].read += 1;
    });

    const kbBars = Object.keys(kbMap).map((slug) => {
      const kb = kbMap[slug];
      const kbPct = kb.total ? Math.round((kb.read / kb.total) * 100) : 0;
      return `<div class="stats-bar-row">
        <div class="stats-bar-top"><span>${kb.title}</span><span>${kb.read} / ${kb.total} 篇 (${kbPct}%)</span></div>
        <div class="stats-bar-track"><div class="stats-bar-fill" style="width:${kbPct}%"></div></div>
      </div>`;
    }).join('');

    const recentDocs = Object.entries(s.docs || {})
      .sort((a, b) => (b[1].lastAt || 0) - (a[1].lastAt || 0))
      .slice(0, 6);

    const recentHtml = recentDocs.length === 0
      ? '<p style="color:var(--text-muted);font-size:var(--text-sm);margin:0;">暂无文档阅读记录，点开任意知识库文章即可开始记录。</p>'
      : '<ul class="stats-recent-list">' + recentDocs.map(([url, info]) => {
          const badge = info.completed ? '已读完' : ('进度 ' + (info.maxDepth || 0) + '%');
          return `<li><a href="${hubPrefix}${url}"><span>${info.title}</span><span class="stats-recent-meta">${fmtDuration(info.seconds || 0)} · ${badge}</span></a></li>`;
        }).join('') + '</ul>';

    const searchesHtml = (s.searches && s.searches.length)
      ? '<p style="color:var(--text-secondary);font-size:var(--text-sm);margin:0;">最近检索：' + s.searches.slice(0, 8).map((x) => `<code>${x.term}</code>`).join(' ') + '</p>'
      : '';

    statsBody.innerHTML = `
      <div class="stats-kpi-grid">
        <div class="stats-kpi"><div class="stats-kpi-val">${readCount} / ${totalDocs}</div><div class="stats-kpi-label">已读文档数 (${pct}%)</div></div>
        <div class="stats-kpi"><div class="stats-kpi-val">${fmtDuration(s.totalSeconds || 0)}</div><div class="stats-kpi-label">有效阅读时长</div></div>
        <div class="stats-kpi"><div class="stats-kpi-val">${s.copies || 0}</div><div class="stats-kpi-label">模板复制次数</div></div>
        <div class="stats-kpi"><div class="stats-kpi-val">${taskDone}${taskTotal ? ' / ' + taskTotal : ''}</div><div class="stats-kpi-label">清单已勾选项</div></div>
      </div>
      <div class="stats-section"><h3>各知识库阅读进度</h3><div class="stats-progress-list">${kbBars}</div></div>
      <div class="stats-section"><h3>最近阅读记录</h3>${recentHtml}</div>
      ${searchesHtml ? '<div class="stats-section"><h3>站内检索偏好</h3>' + searchesHtml + '</div>' : ''}
    `;

    if (statsProviderStatus) {
      if (!allowExternal) {
        statsProviderStatus.textContent = '当前为本地环境，已自动屏蔽外部统计上报';
      } else if (activeProviders.length > 0) {
        statsProviderStatus.textContent = '已启用全站统计：' + activeProviders.join(' · ');
      } else {
        statsProviderStatus.textContent = '外部统计未启用（可在仓库 analytics.json 填入 pvuv.ai / GA4 等 ID）';
      }
    }
  }

  function openStats() {
    if (!statsModal) return;
    renderStatsModal();
    statsModal.classList.add('open');
  }
  function closeStats() {
    statsModal && statsModal.classList.remove('open');
  }

  if (statsTrigger) statsTrigger.addEventListener('click', openStats);
  if (statsClose) statsClose.addEventListener('click', closeStats);
  if (statsModal) {
    statsModal.addEventListener('click', (e) => {
      if (e.target === statsModal) closeStats();
    });
  }
  if (statsExportBtn) {
    statsExportBtn.addEventListener('click', () => {
      const blob = new Blob([JSON.stringify(loadStore(), null, 2)], { type: 'application/json' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'kb-reading-analytics.json';
      a.click();
    });
  }
  if (statsClearBtn) {
    statsClearBtn.addEventListener('click', () => {
      localStorage.removeItem(STORE_KEY);
      renderStatsModal();
    });
  }

  document.addEventListener('keydown', (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      openSearch();
    } else if (e.key === 'Escape') {
      closeSearch();
      closeStats();
      lightbox && lightbox.classList.remove('open');
    }
  });
})();
"""


def build_sidebar(kb: KnowledgeBase, current_url: str, kb_prefix: str, hub_prefix: str) -> str:
    parts: List[str] = [
        '<div class="nav-group">',
        '<div class="nav-group-title">导航入口</div>',
        '<ul class="nav-list">',
        f'<li><a class="nav-link" href="{hub_prefix}index.html">← 全部知识库</a></li>',
        f'<li><a class="nav-link {"active" if current_url == "index.html" else ""}" href="{kb_prefix}index.html">本库首页</a></li>',
        "</ul></div>",
    ]
    for sec in kb.sections:
        entries = kb.docs_by_sec.get(sec, [])
        if not entries:
            continue
        sec_label = kb.section_meta.get(sec, {}).get("label", sec)
        parts.append('<div class="nav-group">')
        parts.append(f'<div class="nav-group-title">{html.escape(sec_label)}</div>')
        parts.append('<ul class="nav-list">')
        for d in entries:
            url = d.rel_html.as_posix()
            active = " active" if url == current_url else ""
            if d.rel_md.name == "README.md":
                label = "总览说明 (README)"
            elif re.search(r"[\u4e00-\u9fff]", d.rel_md.stem):
                label = d.rel_md.stem
            else:
                label = d.title
            parts.append(
                f'<li><a class="nav-link{active}" href="{kb_prefix}{html.escape(url)}">{html.escape(label)}</a></li>'
            )
        parts.append("</ul></div>")
    return "\n".join(parts)


def render_shell(
    page_title: str,
    brand_title: str,
    brand_href: str,
    hub_prefix: str,
    kb_slug: str,
    show_hub_back: bool,
    body_inner: str,
    is_hub: bool = False,
    doc_url: str = "",
    doc_title: str = "",
) -> str:
    back_btn = (
        f'<a class="hub-back-link" href="{hub_prefix}index.html">← 全部知识库</a>'
        if show_hub_back
        else ""
    )
    menu_btn = '<button type="button" class="menu-btn" id="menuToggle">目录</button>' if not is_hub else ""
    return f"""<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(page_title)}</title>
  <link rel="stylesheet" href="{hub_prefix}assets/style.css">
</head>
<body data-hub-prefix="{hub_prefix}" data-kb-slug="{html.escape(kb_slug)}" data-doc-url="{html.escape(doc_url)}" data-doc-title="{html.escape(doc_title or page_title)}">
  <header class="topbar">
    <div class="topbar-left">
      {menu_btn}
      {back_btn}
      <a class="brand" href="{html.escape(brand_href)}">
        <span class="brand-dot"></span>
        <span>{html.escape(brand_title)}</span>
      </a>
    </div>
    <div class="topbar-actions">
      <button type="button" class="search-trigger" id="searchTrigger">
        <span>搜索全部文档</span>
        <span class="kbd">⌘K</span>
      </button>
      <button type="button" class="search-trigger" id="statsTrigger">
        <span>阅读统计</span>
      </button>
      <div class="theme-segment" role="group" aria-label="阅读主题">
        <button type="button" class="theme-btn" data-theme-val="light">浅色</button>
        <button type="button" class="theme-btn" data-theme-val="paper">纸感</button>
        <button type="button" class="theme-btn" data-theme-val="dark">深色</button>
      </div>
    </div>
  </header>

  {body_inner}

  <div class="modal-backdrop" id="searchModal" role="dialog" aria-modal="true" aria-label="全文检索">
    <div class="search-modal">
      <div class="search-input-wrap">
        <input type="text" id="searchInput" class="search-input" placeholder="输入关键词跨库检索（如：PMF、定价、留存率、访谈）...">
      </div>
      <div class="search-results" id="searchResults"></div>
    </div>
  </div>

  <div class="modal-backdrop" id="statsModal" role="dialog" aria-modal="true" aria-label="阅读与数据分析">
    <div class="stats-modal">
      <div class="stats-header">
        <h2>阅读与学习数据分析</h2>
        <button type="button" class="stats-close" id="statsClose">关闭</button>
      </div>
      <div class="stats-body" id="statsBody"></div>
      <div class="stats-footer">
        <span id="statsProviderStatus">统计状态加载中...</span>
        <div class="stats-actions">
          <button type="button" class="stats-btn" id="statsExportBtn">导出 JSON</button>
          <button type="button" class="stats-btn" id="statsClearBtn">清空本地记录</button>
        </div>
      </div>
    </div>
  </div>

  <div class="lightbox" id="imgLightbox">
    <img id="lightboxTarget" src="" alt="">
  </div>

  <script src="{hub_prefix}assets/analytics-config.js"></script>
  <script src="{hub_prefix}assets/search-index.js"></script>
  <script src="{hub_prefix}assets/app.js"></script>
</body>
</html>
"""


def build_kb_portal_html(kb: KnowledgeBase) -> str:
    cover_html = ""
    if kb.cover:
        cover_html = (
            f'<figure class="doc-figure">'
            f'<img src="{html.escape(kb.cover)}" alt="{html.escape(kb.title)}" class="zoomable-img">'
            f'<figcaption>{html.escape(kb.title)} · 点击图片可放大</figcaption>'
            f"</figure>"
        )

    stages_html = ""
    if kb.stages:
        cards = "\n".join(
            f'<a class="stage-card" href="{html.escape(st["href"])}">'
            f'<div class="stage-card-meta">{html.escape(st.get("meta", ""))}</div>'
            f'<div class="stage-card-title">{html.escape(st["title"])}</div>'
            f'<p class="stage-card-desc">{html.escape(st.get("desc", ""))}</p>'
            f"</a>"
            for st in kb.stages
        )
        stages_html = f'<h2>按当前阶段直接进入</h2><div class="stage-grid">{cards}</div>'

    dir_blocks: List[str] = []
    for sec in kb.sections:
        entries = kb.docs_by_sec.get(sec, [])
        if not entries:
            continue
        meta = kb.section_meta.get(sec, {"label": sec, "desc": ""})
        links_html = "\n".join(
            f'<li><a href="{html.escape(d.rel_html.as_posix())}">'
            f'<span>{html.escape(d.title)}</span>'
            f'<span class="dir-time">{d.read_minutes} 分钟</span>'
            f"</a></li>"
            for d in entries
        )
        dir_blocks.append(
            f'<div class="dir-block">'
            f'<h3>{html.escape(meta["label"])}</h3>'
            f'<p class="dir-block-desc">{html.escape(meta["desc"])}</p>'
            f'<ul class="dir-links">{links_html}</ul>'
            f"</div>"
        )

    main_html = f"""
    <div class="portal-header">
      <h1>{html.escape(kb.title)}</h1>
      <p class="portal-lead">{html.escape(kb.subtitle)}（共 {len(kb.docs)} 篇文档）</p>
      {cover_html}
    </div>
    <div class="article-body">
      {stages_html}
      <h2>全部文档索引（共 {len(kb.docs)} 篇）</h2>
      <div class="dir-grid">
        {"".join(dir_blocks)}
      </div>
    </div>
    """

    sidebar = build_sidebar(kb, "index.html", "", "../")
    toc_html = '<div class="toc-title">本页导航</div><ul class="toc-list"><li class="toc-item"><a href="#" onclick="window.scrollTo({top:0,behavior:\'smooth\'});return false;">回到顶部</a></li></ul>'
    body_inner = f"""
    <div class="layout">
      <aside class="sidebar" id="sidebarNav">{sidebar}</aside>
      <main class="main-col"><article class="article-sheet">{main_html}</article></main>
      <aside class="toc-col">{toc_html}</aside>
    </div>
    """
    return render_shell(
        page_title=kb.title,
        brand_title=kb.title,
        brand_href="index.html",
        hub_prefix="../",
        kb_slug=kb.slug,
        show_hub_back=True,
        body_inner=body_inner,
    )


def build_global_hub_html(kbs: List[KnowledgeBase]) -> str:
    total_docs = sum(len(kb.docs) for kb in kbs)
    cards: List[str] = []
    for kb in kbs:
        total_min = sum(d.read_minutes for d in kb.docs)
        cover_block = ""
        if kb.cover:
            cover_block = (
                f'<div class="kb-cover">'
                f'<img src="{html.escape(kb.slug)}/{html.escape(kb.cover)}" alt="{html.escape(kb.title)}" loading="lazy">'
                f"</div>"
            )
        cards.append(
            f'<a class="kb-card" href="{html.escape(kb.slug)}/index.html">'
            f"{cover_block}"
            f'<div class="kb-card-body">'
            f'<h2 class="kb-card-title">{html.escape(kb.title)}</h2>'
            f'<p class="kb-card-desc">{html.escape(kb.subtitle or "点击进入阅读完整文档与执行清单")}</p>'
            f'<div class="kb-card-footer">'
            f"<span>{len(kb.docs)} 篇文档 · 约 {total_min} 分钟</span>"
            f'<span class="kb-enter">进入知识库 →</span>'
            f"</div></div></a>"
        )

    body_inner = f"""
    <main class="hub-main">
      <div class="hub-head">
        <h1>知识库发布中心</h1>
        <p class="hub-lead">当前共收录 {len(kbs)} 个独立知识库、{total_docs} 篇实战文档；点击卡片进入各自独立入口，或按 ⌘K 跨库检索。</p>
      </div>

      <section class="kb-grid" aria-label="全部知识库">
        {"".join(cards)}
      </section>
    </main>
    """
    return render_shell(
        page_title="知识库发布中心",
        brand_title="知识库发布中心",
        brand_href="index.html",
        hub_prefix="",
        kb_slug="",
        show_hub_back=False,
        body_inner=body_inner,
        is_hub=True,
    )


def load_kb(kb_dir: Path) -> KnowledgeBase:
    cfg: Dict[str, Any] = {}
    cfg_file = kb_dir / "kb.json"
    if cfg_file.exists():
        cfg = json.loads(cfg_file.read_text(encoding="utf-8"))

    rel_paths, raw_sections = discover_kb_docs(kb_dir)
    all_md_map = {p.as_posix(): p for p in rel_paths}

    readme_text = ""
    readme_file = kb_dir / "README.md"
    if readme_file.exists():
        readme_text = readme_file.read_text(encoding="utf-8")

    fallback_title, fallback_sub = extract_title_and_subtitle(readme_text, kb_dir.name)
    title = str(cfg.get("title") or fallback_title)
    subtitle = str(cfg.get("subtitle") or fallback_sub or "实战方法论与可落地知识库")
    order = int(cfg.get("order", 100))
    cover = cfg.get("cover") or extract_first_image(readme_text)
    stages = list(cfg.get("stages", []))
    section_meta = dict(DEFAULT_SECTION_META)
    section_meta.update(cfg.get("section_meta", {}))

    docs: List[DocEntry] = []
    docs_by_sec: Dict[str, List[DocEntry]] = {}
    for rel in rel_paths:
        raw = (kb_dir / rel).read_text(encoding="utf-8")
        section = "总览" if len(rel.parts) == 1 else rel.parts[0]
        doc_title, doc_sub = extract_title_and_subtitle(raw, rel.stem)
        words, minutes = estimate_reading(raw)
        renderer = MarkdownRenderer(kb_dir.name, rel, all_md_map)
        body_html = renderer.render_blocks(raw.splitlines())
        plain = re.sub(r"\s+", " ", strip_md_inline(raw)).strip()

        entry = DocEntry(
            kb_slug=kb_dir.name,
            rel_md=rel,
            rel_html=rel.with_suffix(".html"),
            section=section,
            title=doc_title,
            subtitle=doc_sub,
            word_count=words,
            read_minutes=minutes,
            raw_text=raw,
            toc=renderer.toc,
            html_body=body_html,
            plain_text=plain,
            has_tasks=renderer.task_counter > 0,
        )
        docs.append(entry)
        docs_by_sec.setdefault(section, []).append(entry)

    return KnowledgeBase(
        slug=kb_dir.name,
        path=kb_dir,
        title=title,
        subtitle=subtitle,
        order=order,
        cover=cover,
        stages=stages,
        section_meta=section_meta,
        sections=raw_sections,
        docs=docs,
        docs_by_sec=docs_by_sec,
    )


def copy_kb_assets(kb: KnowledgeBase, out_kb_dir: Path) -> None:
    """Copy assets/ and any non-markdown image/media files inside the KB."""
    for p in kb.path.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(kb.path)
        if any(part.startswith(".") for part in rel.parts):
            continue
        if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".pdf"}:
            # Skip raw svg source folder if assets/images already holds rendered pngs
            if rel.parts[:2] == ("assets", "svg"):
                continue
            dest = out_kb_dir / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, dest)


def main() -> None:
    if not KBS_DIR.exists():
        raise SystemExit(f"Missing {KBS_DIR}")

    kb_dirs = [
        d for d in KBS_DIR.iterdir()
        if d.is_dir() and not d.name.startswith(".") and d.name != "__pycache__"
    ]
    kbs = sorted([load_kb(d) for d in kb_dirs], key=lambda k: (k.order, k.slug))

    if PUBLISH_DIR.exists():
        shutil.rmtree(PUBLISH_DIR)
    (PUBLISH_DIR / "assets").mkdir(parents=True, exist_ok=True)

    (PUBLISH_DIR / "assets" / "style.css").write_text(render_css(), encoding="utf-8")
    (PUBLISH_DIR / "assets" / "app.js").write_text(render_js(), encoding="utf-8")

    analytics_cfg: Dict[str, Any] = {"allowed_hosts": ["miya65120.github.io"], "local_dashboard": {"enabled": True}}
    if ANALYTICS_FILE.exists():
        analytics_cfg = json.loads(ANALYTICS_FILE.read_text(encoding="utf-8"))
    (PUBLISH_DIR / "assets" / "analytics-config.js").write_text(
        "window.KB_ANALYTICS_CONFIG = " + json.dumps(analytics_cfg, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    search_records: List[Dict[str, str]] = []
    for kb in kbs:
        out_kb_dir = PUBLISH_DIR / kb.slug
        out_kb_dir.mkdir(parents=True, exist_ok=True)
        copy_kb_assets(kb, out_kb_dir)

        # KB independent entry page
        (out_kb_dir / "index.html").write_text(build_kb_portal_html(kb), encoding="utf-8")

        for idx, doc in enumerate(kb.docs):
            depth = len(doc.rel_html.parts) - 1
            kb_prefix = "../" * depth if depth > 0 else ""
            hub_prefix = "../" * (depth + 1)
            sec_label = kb.section_meta.get(doc.section, {}).get("label", doc.section)
            sidebar = build_sidebar(kb, doc.rel_html.as_posix(), kb_prefix, hub_prefix)

            task_bar = ""
            if doc.has_tasks:
                task_bar = (
                    '<div class="task-toolbar">'
                    '<span id="taskProgressText">清单进度加载中...</span>'
                    '<button type="button" class="task-reset-btn" id="taskResetBtn">重置本页勾选</button>'
                    "</div>"
                )

            prev_doc = kb.docs[idx - 1] if idx > 0 else None
            next_doc = kb.docs[idx + 1] if idx + 1 < len(kb.docs) else None
            pager_left = (
                f'<a class="pager-link prev" href="{kb_prefix}{html.escape(prev_doc.rel_html.as_posix())}">'
                f'<span class="pager-dir">← 上一篇</span><span class="pager-title">{html.escape(prev_doc.title)}</span></a>'
                if prev_doc
                else "<div></div>"
            )
            pager_right = (
                f'<a class="pager-link next" href="{kb_prefix}{html.escape(next_doc.rel_html.as_posix())}">'
                f'<span class="pager-dir">下一篇 →</span><span class="pager-title">{html.escape(next_doc.title)}</span></a>'
                if next_doc
                else "<div></div>"
            )

            main_html = f"""
            <div class="doc-meta-line">
              <a href="{kb_prefix}index.html">{html.escape(kb.title)}</a>
              <span class="doc-meta-sep">/</span>
              <span>{html.escape(sec_label)}</span>
              <span class="doc-meta-sep">·</span>
              <span>约 {doc.word_count:,} 字 · 预计阅读 {doc.read_minutes} 分钟</span>
            </div>
            {task_bar}
            <div class="article-body">
              {doc.html_body}
            </div>
            <nav class="doc-pager" aria-label="文档翻页">
              {pager_left}
              {pager_right}
            </nav>
            """

            if doc.toc:
                toc_items = "\n".join(
                    f'<li class="toc-item lvl-{lvl}"><a href="#{hid}">{html.escape(htext)}</a></li>'
                    for lvl, htext, hid in doc.toc
                )
                toc_html = f'<div class="toc-title">本页大纲</div><ul class="toc-list">{toc_items}</ul>'
            else:
                toc_html = ""

            body_inner = f"""
            <div class="layout">
              <aside class="sidebar" id="sidebarNav">{sidebar}</aside>
              <main class="main-col"><article class="article-sheet">{main_html}</article></main>
              <aside class="toc-col">{toc_html}</aside>
            </div>
            """

            out_file = out_kb_dir / doc.rel_html
            out_file.parent.mkdir(parents=True, exist_ok=True)
            out_file.write_text(
                render_shell(
                    page_title=f"{doc.title} · {kb.title}",
                    brand_title=kb.title,
                    brand_href=f"{kb_prefix}index.html",
                    hub_prefix=hub_prefix,
                    kb_slug=kb.slug,
                    show_hub_back=True,
                    body_inner=body_inner,
                    doc_url=f"{kb.slug}/{doc.rel_html.as_posix()}",
                    doc_title=doc.title,
                ),
                encoding="utf-8",
            )

            search_records.append(
                {
                    "kbSlug": kb.slug,
                    "kbTitle": kb.title,
                    "title": doc.title,
                    "section": sec_label,
                    "url": f"{kb.slug}/{doc.rel_html.as_posix()}",
                    "text": doc.plain_text[:4000],
                }
            )

    (PUBLISH_DIR / "assets" / "search-index.js").write_text(
        "window.KB_SEARCH_INDEX = " + json.dumps(search_records, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    # Global Hub Portal
    (PUBLISH_DIR / "index.html").write_text(build_global_hub_html(kbs), encoding="utf-8")

    # Add .nojekyll for GitHub Pages compatibility
    (PUBLISH_DIR / ".nojekyll").write_text("", encoding="utf-8")

    print(
        f"Published {len(kbs)} knowledge base(s), {len(search_records)} document(s) into {PUBLISH_DIR.relative_to(ROOT)}/"
    )


if __name__ == "__main__":
    main()
