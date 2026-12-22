"""Typeset a UTF-8 letter as a self-contained, printable HTML page."""

import argparse
import re
from html import escape
from pathlib import Path

PAGE = """<!doctype html>
<html lang="zh">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'">
<title>见字如年</title>
<style>
  :root { color-scheme: light dark; }
  body {
    margin: auto;
    max-width: 34em;
    padding: clamp(1.3rem, 6vw, 5rem);
    font: clamp(1.05rem, 2.2vw, 1.25rem)/1.95 "Songti SC", SimSun, serif;
    color: #302d28;
    background: #faf8f2;
  }
  article::before {
    content: "";
    display: block;
    width: 2em;
    margin-bottom: 2.5em;
    border-top: 2px solid #a24a36;
  }
  p {
    margin: 0 0 1.2em;
    white-space: pre-wrap;
    overflow-wrap: anywhere;
    line-break: strict;
    orphans: 2;
    widows: 2;
  }
  @media (prefers-color-scheme: dark) {
    body { color: #e6dfd3; background: #22211f; }
  }
  @page { margin: 24mm; }
  @media print {
    body { padding: 0; font-size: 12pt; color: black; background: white; }
    p:first-child { break-after: avoid; }
    p:last-child { break-inside: avoid; }
  }
</style>
<article>
%s
</article>
</html>
"""


def render(text: str) -> str:
    if not text.strip():
        raise ValueError("信件为空。")
    paragraphs = re.split(r"\n(?:[ \t]*\n)+", text.strip())
    return PAGE % "\n".join(f'<p dir="auto">{escape(p)}</p>' for p in paragraphs)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="UTF-8 plain text")
    parser.add_argument("output", type=Path, help="New HTML file")
    args = parser.parse_args()
    try:
        page = render(args.source.read_text(encoding="utf-8-sig"))
        with args.output.open("x", encoding="utf-8") as output:
            output.write(page)
    except FileExistsError:
        parser.error("目标文件已存在，请换一个文件名。")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
