#!/usr/bin/env python3
"""Render the English Markdown edition into a static HTML reader page."""

from __future__ import annotations

from pathlib import Path

import markdown


ROOT = Path(__file__).resolve().parent.parent
EN_MARKDOWN = ROOT / "CodexOrangeBook.en.md"
EN_HTML = ROOT / "en.html"


def render_english_markdown() -> str:
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "sane_lists", "attr_list"],
        output_format="html5",
    )
    return md.convert(EN_MARKDOWN.read_text(encoding="utf-8"))


def build_document(content_html: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Codex Orange Book</title>
  <style>
    :root {{
      color-scheme: light;
      --ink: #181410;
      --muted: #665e55;
      --line: #d8d1c8;
      --paper: #fbfaf8;
      --panel: #ffffff;
      --orange: #f2660a;
      --orange-deep: #b74600;
      --blue: #24558f;
      --code: #1f1c18;
    }}

    * {{ box-sizing: border-box; }}

    html,
    body {{
      margin: 0;
      min-height: 100%;
      background: var(--paper);
      color: var(--ink);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, sans-serif;
    }}

    .topbar {{
      position: sticky;
      top: 0;
      z-index: 2;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 24px;
      padding: 18px 24px;
      border-bottom: 1px solid var(--line);
      background: rgba(255, 255, 255, .96);
      backdrop-filter: blur(12px);
    }}

    .title {{ min-width: 0; }}

    .eyebrow {{
      margin: 0 0 4px;
      color: var(--orange-deep);
      font-size: 12px;
      font-weight: 700;
      letter-spacing: .14em;
      text-transform: uppercase;
    }}

    h1 {{
      margin: 0;
      font-size: clamp(22px, 3vw, 34px);
      line-height: 1.16;
      letter-spacing: 0;
    }}

    .summary,
    .reader-note {{
      margin: 7px 0 0;
      color: var(--muted);
      font-size: 14px;
      line-height: 1.55;
    }}

    .actions {{
      display: flex;
      flex-wrap: wrap;
      justify-content: flex-end;
      gap: 10px;
      flex: none;
    }}

    .language-switcher {{
      display: inline-flex;
      overflow: hidden;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: var(--panel);
    }}

    .language-switcher a,
    .language-switcher span {{
      display: inline-flex;
      align-items: center;
      min-height: 38px;
      padding: 0 12px;
      color: var(--ink);
      font-size: 14px;
      font-weight: 650;
      text-decoration: none;
      white-space: nowrap;
    }}

    .language-switcher a + span,
    .language-switcher span + a {{
      border-left: 1px solid var(--line);
    }}

    .language-switcher [aria-current="page"] {{
      background: var(--orange);
      color: #fff;
    }}

    .button {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-height: 38px;
      padding: 0 14px;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: var(--panel);
      color: var(--ink);
      font-size: 14px;
      font-weight: 650;
      text-decoration: none;
      white-space: nowrap;
    }}

    .button.primary {{
      border-color: var(--orange);
      background: var(--orange);
      color: #fff;
    }}

    .button:hover,
    .button:focus-visible,
    .language-switcher a:hover,
    .language-switcher a:focus-visible {{
      border-color: var(--blue);
      outline: none;
    }}

    main {{
      width: min(100%, 980px);
      margin: 0 auto;
      padding: 32px 24px 72px;
    }}

    article {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: clamp(22px, 4vw, 48px);
    }}

    article h1,
    article h2,
    article h3,
    article h4,
    article h5,
    article h6 {{
      line-height: 1.3;
      color: var(--ink);
      letter-spacing: 0;
    }}

    article h1 {{
      margin-top: 0;
      padding-bottom: 16px;
      border-bottom: 3px solid var(--orange);
      font-size: clamp(30px, 4vw, 44px);
    }}

    article h2 {{
      margin-top: 40px;
      padding-left: 14px;
      border-left: 5px solid var(--orange);
      font-size: 26px;
    }}

    article h3 {{ margin-top: 30px; color: var(--orange-deep); }}
    article h4 {{ margin-top: 24px; }}

    article p,
    article li {{
      color: var(--ink);
      line-height: 1.72;
    }}

    article blockquote {{
      margin: 18px 0;
      padding: 14px 18px;
      border-left: 4px solid var(--orange);
      background: #fff6ef;
      color: var(--muted);
    }}

    article blockquote p {{ margin: 0; color: inherit; }}
    article a {{ color: var(--orange-deep); }}

    article table {{
      width: 100%;
      border-collapse: collapse;
      margin: 18px 0 24px;
      font-size: 14px;
    }}

    article th,
    article td {{
      border: 1px solid #e0dacf;
      padding: 9px 11px;
      text-align: left;
      vertical-align: top;
    }}

    article th {{
      background: #f7efe6;
      font-weight: 700;
    }}

    article code {{
      border-radius: 4px;
      background: #f2efe9;
      padding: 2px 5px;
      font-family: "SF Mono", Menlo, Consolas, monospace;
      font-size: .92em;
    }}

    article pre {{
      overflow-x: auto;
      margin: 16px 0 24px;
      border-radius: 6px;
      background: var(--code);
      color: #f4efe8;
      padding: 16px 18px;
    }}

    article pre code {{
      background: transparent;
      color: inherit;
      padding: 0;
    }}

    article img {{
      display: block;
      max-width: 100%;
      height: auto;
      margin: 12px auto;
      border: 1px solid #ececec;
      border-radius: 4px;
    }}

    @media (max-width: 760px) {{
      .topbar {{
        align-items: stretch;
        flex-direction: column;
        padding: 16px;
      }}

      .actions {{
        display: grid;
        grid-template-columns: 1fr;
      }}

      .language-switcher,
      .button {{
        width: 100%;
      }}

      .language-switcher a,
      .language-switcher span,
      .button {{
        justify-content: center;
      }}

      main {{
        padding: 18px 12px 48px;
      }}

      article {{
        padding: 20px 16px;
      }}
    }}
  </style>
</head>
<body>
  <header class="topbar">
    <div class="title">
      <p class="eyebrow">Unofficial Codex Guide</p>
      <h1>Codex Orange Book</h1>
      <p class="summary">A practical guide from setup to real-world Codex workflows.</p>
      <p class="reader-note">Machine-assisted English edition. Verify fast-changing product details against official docs and your account UI.</p>
    </div>
    <nav class="actions" aria-label="Reading and language options">
      <div class="language-switcher" aria-label="Language">
        <a href="./index.html" hreflang="zh-CN">中文</a>
        <span aria-current="page">English</span>
      </div>
      <a class="button primary" href="./CodexOrangeBook.en.md">English Markdown</a>
      <a class="button" href="./Codex橙皮书.pdf" target="_blank" rel="noopener">Original Chinese PDF</a>
    </nav>
  </header>

  <main>
    <article>
{content_html}
    </article>
  </main>
</body>
</html>
"""


def build() -> None:
    document = build_document(render_english_markdown())
    EN_HTML.write_text(document, encoding="utf-8")
    print(f"Generated {EN_HTML.relative_to(ROOT)} ({len(document)} bytes)")


if __name__ == "__main__":
    build()
