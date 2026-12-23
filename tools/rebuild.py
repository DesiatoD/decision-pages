#!/usr/bin/env python3
"""Put the current engine under existing pages: python3 tools/rebuild.py showcase/news/*.html

Keeps each page's own region (LOOKS to the engine line), its title, search description and
fonts link. Everything else comes from skill/decisions-page/engine.html.
"""
import re, sys
from pathlib import Path

ENGINE = Path(__file__).resolve().parent.parent / 'skill/decisions-page/engine.html'
START, END = '// ---------- LOOKS', '// ================= ENGINE: do not edit below this line'
HEAD = [r'<title>.*?</title>', r'<meta name="claude:search"[^>]*>', r'<link href="https://fonts\.googleapis[^>]*>']


def region(text):
    return text.index(START), text.index(END)


engine = ENGINE.read_text()
for name in sys.argv[1:]:
    page = Path(name).read_text()
    if START not in page:
        print(f'{name}: not a decisions page, skipped')
        continue
    (a, b), (c, d) = region(engine), region(page)
    out = engine[:a] + page[c:d] + engine[b:]
    for pattern in HEAD:
        own = re.search(pattern, page, re.S)
        if own:
            out = re.sub(pattern, lambda _: own.group(0), out, count=1, flags=re.S)
    Path(name).write_text(out)
    print(f'{name}: rebuilt')
