# 多知识库实战发布仓（Knowledge Base Hub）

这是一个支持**单仓库管理多个独立知识库**并自动发布到 **GitHub Pages** 的静态知识库工程。

## 目录结构

```text
├── kbs/                         # 所有知识库统一存放在此目录下
│   └── lean-startup/            # 知识库 1：轻资产创业实战知识库
│       ├── kb.json              # 可选元数据（标题、简介、封面、排序）
│       ├── README.md
│       └── ...                  # 任意子目录与 Markdown 文档
├── scripts/
│   └── build_site.py            # 静态站点构建脚本（输出至 publish/）
├── .github/workflows/
│   └── deploy-pages.yml         # 推送 main 分支自动构建并发布 GitHub Pages
└── publish/                     # 本地生成的静态 HTML（不入库，由 Actions 自动生成）
```

## 如何新增一个知识库

1. 在 `kbs/` 下新建目录，例如 `kbs/ai-product/`。
2. 放入你的 Markdown 文档（如 `README.md`、各章节文件夹）和图片（如 `assets/images/...`）。
3. （可选）创建 `kbs/ai-product/kb.json` 自定义名称、简介、排序和封面图：
   ```json
   {
     "title": "AI 产品实战知识库",
     "subtitle": "一句话简介",
     "order": 2,
     "cover": "assets/images/cover.png"
   }
   ```
4. 本地测试构建或直接 `git push`：
   - **总首页**：`publish/index.html`（自动收录全部知识库卡片与跨库全文检索）
   - **独立入口**：`publish/ai-product/index.html`（该知识库自己的目录与阅读站点）

## 本地预览与构建

```bash
python3 scripts/build_site.py
python3 -m http.server 8080 --directory publish
```
