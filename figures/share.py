#!/usr/bin/env python3
"""Make the PNG versions of the preview charts, because social sites don't show SVG.

    python3 figures/share.py

For every post with a `preview:` SVG in its front matter, draws it in light mode on a 1200x630 card
and saves it at the path of `image:`. Needs Chromium.
"""

import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = """<!DOCTYPE html><meta name="color-scheme" content="light">
<style>body{{margin:0;height:630px;display:flex;align-items:center;justify-content:center;background:#fffdf9}}
img{{width:1100px;height:560px;object-fit:contain}}</style><img src="{}">"""


def field(text, name):
    match = re.search(rf"^{name}: /(\S+)$", text, re.MULTILINE)
    return match and ROOT / match[1]


for post in sorted([*ROOT.glob("_drafts/*.markdown"), *ROOT.glob("_posts/*.markdown")]):
    front = post.read_text(encoding="utf-8").split("---")[1]
    svg, png = field(front, "preview"), field(front, "image")
    if not svg or not png:
        continue
    with tempfile.TemporaryDirectory(dir=ROOT / "figures") as folder:
        page = Path(folder) / "card.html"
        page.write_text(PAGE.format(svg.as_uri()), encoding="utf-8")
        subprocess.run(
            ["chromium", "--headless", "--hide-scrollbars", "--blink-settings=preferredColorScheme=1",
             "--force-device-scale-factor=1", "--window-size=1200,630", f"--screenshot={png}", page.as_uri()],
            check=True, capture_output=True,
        )
    print(png.relative_to(ROOT))
