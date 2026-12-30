#!/usr/bin/env python3
"""Draw the charts of the blog posts from the CSV files next to this script.

    python3 figures/draw.py

Writes the SVG files to assets/images/posts/. Needs only the Python standard library.
The colors follow the site's light and dark mode (assets/css/style.css).
"""

import csv
import html
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "assets" / "images" / "posts"

# (CSS for light mode, CSS for dark mode)
BASE = (
    'text{font-family:-apple-system,BlinkMacSystemFont,"Helvetica Neue",Helvetica,Arial,sans-serif;fill:#1f2328}'
    ".m{fill:#6b6f76}.grid{stroke:#ebe6da;stroke-width:1}.ref{stroke:#6b6f76;stroke-width:1.5;stroke-dasharray:4 4}",
    "text{fill:#e6e6e6}.m{fill:#9aa0a6}.grid{stroke:#26302f}.ref{stroke:#9aa0a6}",
)
BARS = (".hi{fill:#0f766e}.lo{fill:#a8a49a}", ".hi{fill:#2dd4bf}.lo{fill:#5d6664}")
LINE = (
    ".line{stroke:#0f766e;stroke-width:2;fill:none}.dot{fill:#0f766e;stroke:#fffdf9;stroke-width:2}",
    ".line{stroke:#2dd4bf}.dot{fill:#2dd4bf;stroke:#141a1a}",
)


def read(name):
    with open(HERE / f"{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(name, title, height, css, body):
    title = html.escape(title)
    style = BASE[0] + css[0] + "@media (prefers-color-scheme:dark){" + BASE[1] + css[1] + "}"
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 {height}" width="720" height="{height}" '
        f'role="img" aria-label="{title}">\n<style>{style}</style>\n'
        f'<text x="0" y="20" font-size="16" font-weight="600">{title}</text>\n' + "\n".join(body) + "\n</svg>\n"
    )
    path = OUT / f"{name}.svg"
    path.write_text(svg, encoding="utf-8")
    print(path.relative_to(HERE.parent))


def number(text):
    """1144 -> 1,144 and 190.4 -> 190.4"""
    return f"{float(text):,.1f}" if "." in text else f"{int(text):,}"


def bar_chart(name, title, column, unit, top, ticks, refs=()):
    """Horizontal bars, one for each row of the CSV. The axis goes from 0 to `top`."""
    rows = read(name)
    left, width, pitch = 250, 400, 46
    bottom = 40 + pitch * len(rows) + 6
    x = lambda value: left + value / top * width
    body = []
    for tick in ticks:
        body.append(f'<line class="grid" x1="{x(tick):.1f}" y1="40" x2="{x(tick):.1f}" y2="{bottom}"/>')
        body.append(f'<text class="m" x="{x(tick):.1f}" y="{bottom + 18}" font-size="12" text-anchor="middle">{tick:,}</text>')
    body.append(f'<text class="m" x="650" y="{bottom + 38}" font-size="12" text-anchor="end">{unit}</text>')
    for i, row in enumerate(rows):
        y = 58.0 + pitch * i
        end = x(float(row[column]))
        length = end - left - 4  # the last 4 px are the round corners
        color = "hi" if row["highlight"] == "yes" else "lo"
        body.append(f'<text x="238" y="{y + 10}" font-size="13" text-anchor="end">{html.escape(row["label"])}</text>')
        body.append(f'<text class="m" x="238" y="{y + 25}" font-size="11.5" text-anchor="end">{html.escape(row["source"])}</text>')
        body.append(f'<path class="{color}" d="M{left},{y} h{length:.1f} a4,4 0 0 1 4,4 v14 a4,4 0 0 1 -4,4 h-{length:.1f} z"/>')
        body.append(f'<text x="{end + 6:.1f}" y="{y + 16}" font-size="13" font-weight="600">{number(row[column])}</text>')
    for value, label in refs:
        body.append(f'<line class="ref" x1="{x(value):.1f}" y1="40" x2="{x(value):.1f}" y2="{bottom}"/>')
        body.append(f'<text class="m" x="{x(value) - 5:.1f}" y="34" font-size="11.5" text-anchor="end">{label}</text>')
    save(name, title, bottom + 46, BARS, body)


def cache_curve(name, title):
    """Bandwidth against data size, with a logarithmic size axis from 2 KB to 400,000 KB."""
    points = [(int(row["size_kb"]), int(row["mb_per_s"])) for row in read(name)]
    x = lambda kb: 70 + 620 * math.log(kb / 2) / math.log(400000 / 2)
    y = lambda mb: 280 - 230 * mb / 10000
    body = []
    for tick in range(0, 10001, 2000):
        body.append(f'<line class="grid" x1="70" y1="{y(tick):.1f}" x2="690" y2="{y(tick):.1f}"/>')
        body.append(f'<text class="m" x="62" y="{y(tick) + 4:.1f}" font-size="12" text-anchor="end">{tick:,}</text>')
    for kb, label in ((4, "4 KB"), (64, "64 KB"), (1024, "1 MB"), (16384, "16 MB"), (262144, "256 MB")):
        body.append(f'<text class="m" x="{x(kb):.1f}" y="298" font-size="12" text-anchor="middle">{label}</text>')
    body.append('<text class="m" x="690" y="326" font-size="12" text-anchor="end">data size (three arrays together)</text>')
    body.append('<text class="m" x="70" y="36" font-size="12">MB/s</text>')
    body.append(f'<line class="ref" x1="{x(256):.1f}" y1="50" x2="{x(256):.1f}" y2="280"/>')
    body.append(f'<text class="m" x="{x(256) + 6:.1f}" y="62" font-size="11.5">256 KB L2 cache</text>')
    body.append('<polyline class="line" points="' + " ".join(f"{x(kb):.1f},{y(mb):.1f}" for kb, mb in points) + '"/>')
    for kb, mb in points:
        body.append(f'<circle class="dot" cx="{x(kb):.1f}" cy="{y(mb):.1f}" r="4"><title>{kb:,} KB: {mb:,} MB/s</title></circle>')
    # Notes on the chart, placed by hand at (KB, MB/s)
    for kb, mb, note in ((3.2, 7660, "about 9,000 MB/s in the cache"), (3000, 1180, "about 560 MB/s from PC133")):
        body.append(f'<text x="{x(kb):.1f}" y="{y(mb):.1f}" font-size="13" font-weight="600">{note}</text>')
    save(name, title, 340, LINE, body)


if __name__ == "__main__":
    bar_chart(
        "pentium-4/memory-bandwidth", "Memory bandwidth with a Pentium 4", "mb_per_s", "MB/s",
        top=3400, ticks=(0, 1000, 2000, 3000), refs=((1066, "PC133 peak"), (3200, "Pentium 4 bus")),
    )
    bar_chart(
        "pentium-4/quake3-640", "Quake III Arena, 640×480, Pentium 4 2.0 GHz", "fps", "frames per second",
        top=280, ticks=(0, 50, 100, 150, 200, 250),
    )
    cache_curve("pentium-4/cache-curve", "Memory bandwidth on maeon by data size")
