#!/usr/bin/env python3
"""Draw the charts of the blog posts from the CSV files next to this script.

    python3 figures/draw.py              all the charts
    python3 figures/draw.py pentium-4    the charts of one post

Writes the SVG files to assets/images/posts/. Needs only the Python standard library.
The colors follow the site's light and dark mode (assets/css/style.css).
README.md in this folder says where the numbers come from.
"""

import csv
import html
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "assets" / "images" / "posts"

# hi and lo: filled shapes, green and gray. lh and ll: lines. m: small gray text.
STYLE = (
    'text{font-family:-apple-system,BlinkMacSystemFont,"Helvetica Neue",Helvetica,Arial,sans-serif;fill:#1f2328}'
    ".m{fill:#6b6f76}.grid{stroke:#ebe6da;stroke-width:1}.ref{stroke:#6b6f76;stroke-width:1.5;stroke-dasharray:4 4}"
    ".hi{fill:#0f766e}.lo{fill:#a8a49a}.rest{fill:#b9b4a6}.area{fill:#0f766e;opacity:.14}"
    ".lh{stroke:#0f766e;fill:none;stroke-width:3}.ll{stroke:#a8a49a;fill:none;stroke-width:2}"
    ".ld{stroke:#a8a49a;fill:none;stroke-width:2;stroke-dasharray:6 4}"
    ".line{stroke:#0f766e;stroke-width:2;fill:none}.dot{fill:#0f766e;stroke:#fffdf9;stroke-width:2}"
    "@media (prefers-color-scheme:dark){text{fill:#e6e6e6}.m{fill:#9aa0a6}.grid{stroke:#26302f}.ref{stroke:#9aa0a6}"
    ".hi,.area{fill:#2dd4bf}.lo,.rest{fill:#5d6664}.lh,.line{stroke:#2dd4bf}.ll,.ld{stroke:#5d6664}"
    ".dot{fill:#2dd4bf;stroke:#141a1a}}"
)
# Only in the drawings of the sauropod
ANIMAL = (
    "<style>.heart,.bad{fill:#c2410c}.person{fill:#1f2328}.tree{fill:#7d8f6b}.good{fill:#0f766e}.water{fill:#3b82a6;opacity:.1}"
    "@media (prefers-color-scheme:dark){.heart,.bad{fill:#fb923c}.person{fill:#e6e6e6}.tree{fill:#62755a}.good{fill:#2dd4bf}.water{fill:#38bdf8}}</style>"
)


# Pieces of a chart. Each one returns a line of SVG.


def num(value):
    """At most one decimal: 200.0 -> 200, 59.349 -> 59.3"""
    return f"{value:.1f}".removesuffix(".0")


def text(x, y, content, size=13, bold=False, anchor=None, gray=False):
    return (
        "<text" + (' class="m"' if gray else "") + f' x="{num(x)}" y="{num(y)}" font-size="{size}"'
        + (' font-weight="600"' if bold else "") + (f' text-anchor="{anchor}"' if anchor else "")
        + f">{html.escape(content)}</text>"
    )


def line(x1, y1, x2, y2, css="grid"):
    return f'<line class="{css}" x1="{num(x1)}" y1="{num(y1)}" x2="{num(x2)}" y2="{num(y2)}"/>'


def rect(x, y, width, height, css, round_corners=False):
    corners = ' rx="2"' if round_corners else ""
    return f'<rect class="{css}" x="{num(x)}" y="{num(y)}" width="{num(width)}" height="{num(height)}"{corners}/>'


def bar(x, y, end, height, css):
    """Horizontal bar from x to end, with round corners at the end."""
    h = num(end - x - 4)
    return f'<path class="{css}" d="M{num(x)},{num(y)} h{h} a4,4 0 0 1 4,4 v{height - 8} a4,4 0 0 1 -4,4 h-{h} z"/>'


def column(x, bottom, top, width, css):
    """Vertical bar from bottom up to top, with round corners at the top."""
    r = min(4, (bottom - top) / 2)
    return (
        f'<path class="{css}" d="M{num(x)},{num(bottom)} V{num(top + r)} a{num(r)},{num(r)} 0 0 1 {num(r)},-{num(r)} '
        f'h{num(width - 2 * r)} a{num(r)},{num(r)} 0 0 1 {num(r)},{num(r)} V{num(bottom)} z"/>'
    )


def curve(points, css, tag="polyline"):
    return f'<{tag} class="{css}" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in points) + '"/>'


def scale(low, high, start, end):
    """Turn a value between low and high into a position between start and end."""
    return lambda value: start + (value - low) / (high - low) * (end - start)


def x_grid(x, ticks, top, bottom):
    for tick in ticks:
        yield line(x(tick), top, x(tick), bottom)
        yield text(x(tick), bottom + 18, f"{tick:,}", 12, anchor="middle", gray=True)


def y_grid(y, ticks, left, right, gap=8):
    for tick in ticks:
        yield line(left, y(tick), right, y(tick))
        yield text(left - gap, y(tick) + 4, f"{tick:,}", 12, anchor="end", gray=True)


def read(name):
    with open(HERE / f"{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(name, label, height, body):
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 {height}" width="720" height="{height}" '
        f'role="img" aria-label="{html.escape(label)}">',
        f"<style>{STYLE}</style>", *body, "</svg>", "",
    ]
    path = OUT / f"{name}.svg"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(svg), encoding="utf-8")
    print(path.relative_to(HERE.parent))


# Pentium 4


def benchmark(name, title, column_name, unit, top, ticks, refs=()):
    """Horizontal bars, one for each row of the CSV."""
    rows = read(name)
    bottom = 40 + 46 * len(rows) + 6
    x = scale(0, top, 250, 650)
    body = [text(0, 20, title, 16, bold=True), *x_grid(x, ticks, 40, bottom)]
    body.append(text(650, bottom + 38, unit, 12, anchor="end", gray=True))
    for i, row in enumerate(rows):
        y, value = 58 + 46 * i, float(row[column_name])
        body.append(text(238, y + 10, row["label"], anchor="end"))
        body.append(text(238, y + 25, row["source"], 11.5, anchor="end", gray=True))
        body.append(bar(250, y, x(value), 22, "hi" if row["highlight"] == "yes" else "lo"))
        body.append(text(x(value) + 6, y + 16, f"{value:,}".removesuffix(".0"), bold=True))
    for value, label in refs:
        body.append(line(x(value), 40, x(value), bottom, "ref"))
        body.append(text(x(value) - 5, 34, label, 11.5, anchor="end", gray=True))
    save(name, title, bottom + 46, body)


def cache_curve():
    points = [(int(row["size_kb"]), int(row["mb_per_s"])) for row in read("pentium-4/cache-curve")]
    log = scale(math.log(2), math.log(400000), 70, 690)
    x, y = lambda kb: log(math.log(kb)), scale(0, 10000, 280, 50)
    title = "Memory bandwidth on maeon by data size"
    body = [text(0, 20, title, 16, bold=True), *y_grid(y, range(0, 10001, 2000), 70, 690)]
    for kb, label in ((4, "4 KB"), (64, "64 KB"), (1024, "1 MB"), (16384, "16 MB"), (262144, "256 MB")):
        body.append(text(x(kb), 298, label, 12, anchor="middle", gray=True))
    body.append(text(690, 326, "data size (three arrays together)", 12, anchor="end", gray=True))
    body.append(text(70, 36, "MB/s", 12, gray=True))
    body.append(line(x(256), 50, x(256), 280, "ref"))
    body.append(text(x(256) + 6, 62, "256 KB L2 cache", 11.5, gray=True))
    body.append(curve([(x(kb), y(mb)) for kb, mb in points], "line"))
    for kb, mb in points:
        tip = f"<title>{kb:,} KB: {mb:,} MB/s</title>"
        body.append(f'<circle class="dot" cx="{num(x(kb))}" cy="{num(y(mb))}" r="4">{tip}</circle>')
    body.append(text(x(3.2), y(7660), "about 9,000 MB/s in the cache", bold=True))
    body.append(text(x(3000), y(1180), "about 560 MB/s from PC133", bold=True))
    save("pentium-4/cache-curve", title, 340, body)


def pentium_4():
    benchmark(
        "pentium-4/memory-bandwidth", "Memory bandwidth with a Pentium 4", "mb_per_s", "MB/s",
        top=3400, ticks=(0, 1000, 2000, 3000), refs=((1066, "PC133 peak"), (3200, "Pentium 4 bus")),
    )
    benchmark(
        "pentium-4/quake3-640", "Quake III Arena, 640×480, Pentium 4 2.0 GHz", "fps", "frames per second",
        top=280, ticks=(0, 50, 100, 150, 200, 250),
    )
    cache_curve()


# Dell N5010


def nice_step(top):
    """A round distance between ticks, for three to six ticks up to top."""
    power = 10 ** math.floor(math.log10(top))
    return next(step * power for step in (0.2, 0.5, 1, 2) if top / (step * power) <= 6)


def three_runs(name, title, unit, tests):
    """One row for each run of the laptop. tests: (row of the CSV, color, name) for each bar of a row.

    While a number is missing from the CSV, the chart is a placeholder: dashed boxes of equal length, without a scale.
    """
    results = {row["test"]: row for row in read("dell-n5010/results")}
    runs = [("arrived", "As it arrived", "Core i5"), ("memory", "+ memory", "Core i5"), ("i7", "+ i7", "Core i7-740QM")]
    values = [results[test][run] for test, _, _ in tests for run, _, _ in runs]
    ready = all(values)
    body = [text(0, 20, title if ready else f"{title} (PLACEHOLDER)", 16, bold=True)]
    if len(tests) > 1:
        for i, (_, css, label) in enumerate(tests):
            body += [rect(470 + 100 * i, 10, 11, 11, css, True), text(486 + 100 * i, 20, label, 12, gray=True)]
    if ready:
        top = max(map(float, values)) * 1.05
        step = nice_step(top)
        x = scale(0, top, 150, 640)
        ticks = [round(step * i, 6) for i in range(int(top / step) + 1)]
        body += x_grid(x, [int(t) if t == int(t) else t for t in ticks], 40, 196)
        body.append(text(640, 234, unit, 12, anchor="end", gray=True))
    for i, (run, label, processor) in enumerate(runs):
        y = 50 + 50 * i
        body += [text(138, y + 16, label, anchor="end"), text(138, y + 31, processor, 11.5, anchor="end", gray=True)]
        height = 36 / len(tests)
        for j, (test, css, _) in enumerate(tests):
            bar_y, thick = y + height * j, int(height) - 2
            middle = bar_y + thick / 2 + 4.5
            if ready:
                value = float(results[test][run])
                body.append(bar(150, bar_y, x(value), thick, css))
                body.append(text(x(value) + 6, middle, f"{value:,}".removesuffix(".0"), bold=True))
            else:
                body.append(f'<rect class="ref" fill="none" x="150" y="{num(bar_y)}" width="300" height="{thick}"/>')
                body.append(text(460, middle, "not measured yet", 12, gray=True))
    save(f"dell-n5010/{name}", title, 244, body)


def dell_n5010():
    three_runs("stream", "STREAM Triad, memory bandwidth", "MB/s, higher is better", [("stream", "hi", "")])
    three_runs("7zip", "7-Zip", "MIPS, higher is better", [("7zip-1", "lo", "1 thread"), ("7zip-all", "hi", "all threads")])
    three_runs("feascript", "FEAScript, simulations per minute", "higher is better", [("feascript", "hi", "")])
    three_runs("glmark2", "glmark2, graphics", "score, higher is better", [("glmark2", "hi", "")])
    three_runs("temperature", "Hottest processor temperature", "°C, lower is better", [("temperature", "hi", "")])


# Console wars


def console_wars():
    x = scale(0, 160, 200, 640)
    body = [text(0, 18, "Millions sold: first to arrive (gray) and best seller (green)", 16, bold=True)]
    body += x_grid(x, (0, 50, 100, 150), 34, 394)
    for row in read("console-wars/first-vs-best"):
        first = row["role"] == "first"
        y = 44 + 59 * (int(row["generation"]) - 1) + (0 if first else 22)
        end = x(float(row["millions"]))
        body.append(text(190, y + 13, f'{row["console"]}, {row["year"]}', anchor="end"))
        body.append(bar(200, y, end, 18, "lo" if first else "hi"))
        body.append(text(end + 7, y + 14, row["label"], bold=True))
    label = "Units sold by the first console and by the best seller of six generations"
    save("console-wars/first-vs-best", label, 420, body)


# Ammonia


def two_beds():
    lines = {}
    for row in read("ammonia/two-beds"):
        lines.setdefault(row["line"], []).append((float(row["temperature_c"]), float(row["ammonia_percent"])))
    x, y = scale(340, 620, 50, 650), scale(0, 40, 290, 45)
    draw = lambda name, css: curve([(x(t), y(p)) for t, p in lines[name]], css)
    (hot, percent), (cold, _) = lines["bed1"][-1], lines["bed2"][0]
    body = [text(0, 18, "Ammonia in the gas, %", 16, bold=True), *y_grid(y, range(0, 41, 10), 50, 650)]
    body += [text(x(t), 310, str(t), 12, anchor="middle", gray=True) for t in range(350, 601, 50)]
    body += [
        text(650, 332, "Temperature, °C", 12, anchor="end", gray=True),
        draw("equilibrium", "ll"), line(x(hot), y(percent), x(cold), y(percent), "ld"),
        draw("bed1", "lh"), draw("bed2", "lh"),
        text(226, 82, "The wall (equilibrium)"), text(275, 256, "First bed"),
        text(168, 175, "Second bed", anchor="end"), text(296, 214, "cooling", anchor="middle"),
    ]
    save("ammonia/two-beds", "Ammonia against temperature in a reactor with two beds", 340, body)


def pellet():
    pellets = {}
    for row in read("ammonia/pellet"):
        pellets.setdefault(row["pellet_mm"], []).append((float(row["distance_from_center"]), float(row["ammonia_percent"])))
    x, y = scale(0, 1, 50, 610), scale(10, 28, 280, 45)
    wall = 25.64  # equilibrium at 450 °C and 262 atm: no reaction above it
    body = [text(0, 18, "Ammonia inside a pellet, %", 16, bold=True), *y_grid(y, (10, 15, 20, 25), 50, 610)]
    body += [line(50, y(wall), 610, y(wall), "ld"), text(610, y(wall) - 7, "The wall: no reaction", anchor="end")]
    for mm, points in pellets.items():
        big = mm == "10"
        body.append(curve([(x(r), y(p)) for r, p in points], "lh" if big else "ll"))
        body.append(text(58, y(points[0][1]) - 7, f"{mm} mm", bold=big))
    body += [text(50, 304, "center", 12, gray=True), text(610, 304, "surface", 12, anchor="end", gray=True)]
    save("ammonia/pellet", "Ammonia inside catalyst pellets, from the center to the surface", 320, body)


def read_population():
    """Year -> (all the people, people without synthetic nitrogen), in billions."""
    return {
        int(row["year"]): (int(row["people"]) / 1e9, int(row["people_without_synthetic_nitrogen"]) / 1e9)
        for row in read("ammonia/population")
    }


def population():
    people = read_population()
    x, y = scale(1900, 2023, 40, 600), scale(0, 8.5, 290, 40)
    total = [(x(year), y(p[0])) for year, p in people.items()]
    without = [(x(year), y(p[1])) for year, p in people.items()]
    body = [text(0, 18, "People on Earth, billions", 16, bold=True), *y_grid(y, (0, 2, 4, 6, 8), 40, 600)]
    body += [text(x(year), 312, str(year), 12, anchor="middle", gray=True) for year in range(1900, 2021, 20)]
    body += [
        curve(total + without[::-1], "area", "polygon"), curve(without, "ll"), curve(total, "lh"),
        text(608, 56, f"Everybody, {people[2023][0]:.1f}", bold=True),
        text(608, 164, "Without this"), text(608, 180, f"nitrogen, {people[2023][1]:.1f}"),
        text(509, 155, "fed from air", anchor="middle"),
    ]
    label = "World population since 1900, and the part that could be fed without synthetic nitrogen"
    save("ammonia/population", label, 325, body)


def growth():
    people = read_population()
    body = [
        text(0, 18, "New people in every 25 years, billions", 16, bold=True),
        rect(0, 34, 12, 12, "hi", round_corners=True), text(18, 45, "fed by synthetic nitrogen"),
        rect(190, 34, 12, 12, "rest", round_corners=True), text(208, 45, "fed without it"),
    ]
    for i, start in enumerate(range(1900, 2000, 25)):
        y = 70 + 56 * i
        new = people[start + 25][0] - people[start][0]
        rest = people[start + 25][1] - people[start][1]
        nitrogen = new - rest
        split = 110 + 230 * nitrogen
        end = split + 2 + 230 * rest
        body += [
            text(0, y + 22, f"{start} to {start + 25}"),
            rect(110, y, split - 110, 34, "hi"), rect(split + 2, y, end - split - 2, 34, "rest"),
            f'<text x="{end + 10:.0f}" y="{y + 22}" font-size="13"><tspan font-weight="600">{new:.1f}</tspan>'
            f", nitrogen {100 * nitrogen / new:.0f}%</text>",
        ]
    save("ammonia/growth", "New people per 25 years, split by whether synthetic nitrogen feeds them", 300, body)


def births_deaths():
    child = {int(row["year"]): float(row["deaths_before_5_percent"]) for row in read("ammonia/child-deaths")}
    x, y = scale(1900, 2023, 32, 300), scale(0, 40, 285, 70)
    body = [
        text(0, 18, "Children who die before age 5", 15, bold=True), text(0, 37, "of every 100 born", gray=True),
        *y_grid(y, range(0, 41, 10), 32, 300, gap=6),
        *(text(x(year), 306, str(year), 12, anchor="middle", gray=True) for year in (1900, 1950, 2000)),
        curve([(x(year), y(share)) for year, share in child.items()], "lh"),
        text(54, 59, f"{child[1900]:.0f} in 1900", bold=True),
        text(300, 226, f"{child[2023]:.0f} in 2023", bold=True, anchor="end"),
    ]
    rows = read("ammonia/births-deaths")
    x, y = scale(1950, 2023, 400, 650), scale(0, 160, 285, 70)
    births, deaths = ([(x(int(row["year"])), y(int(row[key]) / 1e6)) for row in rows] for key in ("births", "deaths"))
    body += [
        text(368, 18, "Births and deaths in the world", 15, bold=True), text(368, 37, "millions per year", gray=True),
        *y_grid(y, (0, 50, 100, 150), 400, 650, gap=6),
        *(text(x(year), 306, str(year), 12, anchor="middle", gray=True) for year in (1950, 1975, 2000, 2023)),
        curve(births + deaths[::-1], "area", "polygon"), curve(births, "lh"), curve(deaths, "ll"),
        text(657, 111, "births", bold=True), text(657, 206, "deaths"), text(530, 167, "new people", anchor="middle"),
    ]
    save("ammonia/births-deaths", "Child deaths since 1900, and births and deaths per year since 1950", 320, body)


def ammonia():
    two_beds()
    pellet()
    population()
    growth()
    births_deaths()


# Debian


def software_axis():
    y = scale(0, 100, 290, 90)
    body = [
        text(0, 20, "Programs missing only on the northern twin (mips)", 16, bold=True),
        rect(0, 34, 12, 12, "hi", round_corners=True), text(18, 45, "needs another missing program"),
        rect(222, 34, 12, 12, "lo", round_corners=True), text(240, 45, "missing by itself"),
        *y_grid(y, range(0, 101, 25), 40, 720, gap=10),
    ]
    for i, row in enumerate(read("software-axis/gap")):
        x, missing, waiting = 64 + 95 * i, int(row["missing_only_on_mips"]), int(row["waiting_for_another_program"])
        if waiting:
            body.append(rect(x, y(waiting), 56, 290 - y(waiting), "hi"))
        body.append(column(x, y(waiting) - (2 if waiting else 0), y(missing), 56, "lo"))
        body.append(text(x + 28, y(missing) - 7, str(missing), bold=True, anchor="middle"))
        body.append(text(x + 28, 310, row["year"], 12, anchor="middle", gray=True))
    save("software-axis/gap", "Programs missing only on mips, by Debian release", 330, body)


# Foundation


def foundation():
    x = scale(0, 100, 200, 660)
    body = [text(0, 18, "How often the best place really wins, in %", 16, bold=True), *x_grid(x, range(0, 101, 25), 50, 276)]
    names = {"1": "1 beginning", "11": "11, like farming on Earth"}
    for i, row in enumerate(read("foundation/beginnings")):
        y, n, percent = 58 + 36 * i, row["beginnings"], float(row["best_place_wins_percent"])
        body.append(text(190, y + 16, names.get(n, f"{int(n):,}"), anchor="end"))
        body.append(bar(200, y, x(percent), 22, "hi" if n == "11" else "lo"))
        body.append(text(x(percent) + 7, y + 16, "over 99" if percent > 99 else f"{percent:.0f}", bold=True))
    body += [line(x(25), 50, x(25), 276, "ld"), text(x(25), 42, "pure luck", 12, anchor="middle", gray=True)]
    label = "How often the best quarter of the galaxy ends as the largest, by number of independent beginnings"
    save("foundation/beginnings", label, 306, body)


# Sauropod


# The parts of the sauropod, with 28 pixels for each meter: the neck lies along x and it is 8 m long, and the feet are at y = 408
NECK = ("M-14,-24 C40,-17 120,-9 218,-6 C230,-9 238,-6 248,0 C250,5 240,7 220,6 C120,10 50,20 -14,30 z")
BODY = (
    # the legs of the far side, then the near ones
    '<path class="lo" opacity="0.6" d="M222,310 h30 l-5,50 l3,48 h-24 l2,-48 z"/>'
    '<path class="lo" opacity="0.6" d="M338,310 h30 l-5,50 l3,48 h-24 l2,-48 z"/>'
    '<path class="lo" d="M396,288 C376,268 350,258 322,252 C285,244 245,246 215,262 C170,284 90,318 4,330 '
    'C90,328 160,318 200,312 C196,330 198,350 202,364 L200,408 L228,408 L230,366 C236,356 242,346 246,338 '
    'C275,350 300,350 318,342 L322,366 L320,408 L348,408 L350,364 C364,352 392,342 402,322 C408,310 406,297 396,288 z"/>'
    '<path class="heart" d="M360,314 c-16,-11 -13,-23 -6,-23 c4,0 6,3 6,6 c0,-3 2,-6 6,-6 c7,0 10,12 -6,23 z"/>'
)


def person(x, ground, meter):
    """1.75 m"""
    k = 1.75 * meter / 49
    return (f'<g class="person" transform="translate({num(x)} {num(ground - 49 * k)}) scale({k:.3f})"><circle cx="0" cy="4" r="4"/>'
            '<path d="M-6,10 h12 v17 h-2.5 v22 h-3 v-18 h-1 v18 h-3 v-22 h-2.5 z"/></g>')


def conifer(x, ground, height, wide):
    """A grown conifer like today's Araucaria: a bare trunk and a crown like an umbrella."""
    top, step = ground - height, height * 0.052
    parts = [f'<path class="lo" d="M{x - 9},{ground} L{x - 3},{num(top + 20)} h6 L{x + 9},{ground} z"/>']
    for i, w in enumerate((26, 44, 58, 68, 72, 66)):         # the branches, from the top
        y, w = top + 22 + step * i, w * wide
        parts.append(f'<path class="tree" d="M{x},{num(y - 22)} C{num(x + w * 0.4)},{num(y - 12)} {num(x + w * 0.8)},{num(y - 10)} {num(x + w)},{num(y - 14)} '
                     f'C{num(x + w - 4)},{num(y + 6)} {x + 16},{num(y + 10)} {x},{num(y + 8)} C{x - 16},{num(y + 10)} {num(x - w + 4)},{num(y + 6)} {num(x - w)},{num(y - 14)} '
                     f'C{num(x - w * 0.8)},{num(y - 10)} {num(x - w * 0.4)},{num(y - 12)} {x},{num(y - 22)} z"/>')
    return "".join(parts)


def sauropod_necks():
    """The animal to scale, with its neck at every angle of the simulation, next to a tree of its time."""
    meter, ground = 18, 460
    k = meter / 28                                           # the paths of the animal are drawn with 28 pixels for each meter
    left = 24                                                # of the tail
    bx, by = left + 372 * k, ground - 108 * k
    title = "What one heart must do to reach the head"
    body = [
        ANIMAL, text(0, 18, title, 16, bold=True), text(0, 38, "mean pressure at the heart, in mmHg", gray=True),
        rect(0, 54, 12, 12, "hi", round_corners=True), text(18, 65, "about as hard as for a giraffe, or easier"),
        rect(0, 76, 12, 12, "lo", round_corners=True), text(18, 87, "harder than for a giraffe"),
        line(0, ground, 720, ground, "ref"),
    ]
    rows = [row for row in read("sauropod/energy") if row["hearts"] == "one"]
    for row in reversed(rows):
        angle = int(row["neck_angle"])
        css, end = "hi" if angle <= 15 else "lo", 8.5 * meter
        body.append(f'<path class="{css}" opacity="{0.9 if angle <= 15 else 0.6}" transform="translate({num(bx)} {num(by)}) rotate({-angle}) scale({k * 8.5 / 8:.3f} {k:.3f})" d="{NECK}"/>')
        a = math.radians(angle)
        x, y = bx + (end + 26) * math.cos(a), by - (end + 26) * math.sin(a)
        if angle == 90:
            body.append(text(x, y - 4, f"90°: {row['pressure_mmhg']}", bold=True, anchor="middle"))
        else:
            body.append(text(x, y + 5, f"{angle}°: {row['pressure_mmhg']}", bold=True))
    body.append(f'<g transform="translate({left} {num(ground - 408 * k)}) scale({k:.3f})">{BODY}</g>')
    body += [person(510, ground, meter), conifer(630, ground, 24 * meter, 0.95)]
    for x, name, size in ((510, "you", ""), (630, "a typical conifer of the time", "24 m or more")):
        body += [text(x, ground + 18, name, 12, bold=True, anchor="middle"), text(x, ground + 33, size, 12, anchor="middle", gray=True)]
    save("sauropod/necks", title + ", for six angles of the neck, next to a conifer of 24 meters", ground + 42, body)


def sauropod_snorkel():
    """The animal to scale, 28 pixels for each meter, with the surface of the water at each depth of the simulation."""
    meter, ground, bx = 28, 424, 372
    by = ground - 108
    title = "One heart under water, with and without breathing"
    rows = read("sauropod/snorkel")
    body = [ANIMAL, text(0, 18, title, 16, bold=True), text(0, 38, "mean pressure that the heart must make, in mmHg", gray=True)]
    for row in rows:                                         # one layer of water for each depth, so the deep part is darker
        y = by - float(row["depth_m"]) * meter
        body += [rect(0, y, 720, ground - y, "water"), line(0, y, 720, y)]
    body.append(line(0, ground, 720, ground, "ref"))
    body.append(f'<path class="lo" transform="translate({bx} {by}) rotate(-90) scale({8.5 / 8:.3f} 1)" d="{NECK}"/>')
    body.append(f'<g transform="translate(0 {ground - 408})">{BODY}</g>')
    body.append(person(436, ground, meter))
    body.append(text(449, ground - 12, "you, holding your breath too", 12, gray=True))
    body.append(text(584, 54, "holds its breath", 12, bold=True, anchor="end"))
    body.append(text(700, 54, "breathes", 12, bold=True, anchor="end"))
    for row in rows:
        depth = float(row["depth_m"]); y = by - depth * meter
        body.append(text(420, y + 17, {8.5: "8.5 m over the heart", 0: "at the heart"}.get(depth, f"{depth:g} m"), 12, gray=True))
        body.append(text(584, y + 18, row["holds_mmhg"], 15, bold=True, anchor="end").replace("<text", '<text class="good"'))
        body.append(text(700, y + 18, row["breathes_mmhg"], 15, bold=True, anchor="end").replace("<text", '<text class="bad"'))
    save("sauropod/snorkel", title + ", for five depths", ground + 12, body)


def sauropod_energy():
    x, y = scale(0, 90, 44, 540), scale(0, 40, 300, 60)
    title = "How much of its energy a sauropod spends on its hearts"
    body = [
        text(0, 18, title, 16, bold=True), text(0, 38, "% of the energy it burns at rest", gray=True),
        *y_grid(y, range(0, 41, 10), 44, 540),
        *(text(x(angle), 318, f"{angle}°", 12, anchor="middle", gray=True) for angle in range(0, 91, 15)),
        text(540, 340, "angle of the neck above the horizontal", 12, anchor="end", gray=True),
        line(44, y(11.8), 540, y(11.8), "ref"), text(549, y(11.8) + 4, "giraffe, one heart, 12%", 12, gray=True),
    ]
    rows = read("sauropod/energy")
    for hearts, css, name, bold in (("one", "ll", "one heart", False), ("second_middle", "ld", "second heart mid-neck", False),
                                    ("second_low", "lh", "second heart low in the neck", True)):
        points = [(int(row["neck_angle"]), float(row["percent_of_metabolism"])) for row in rows if row["hearts"] == hearts]
        body.append(curve([(x(angle), y(percent)) for angle, percent in points], css))
        end = y(points[-1][1])
        body.append(text(549, end - 2, f"{points[-1][1]:.0f}%", bold=True))
        body.append(text(549, end + 14, name, 12, bold=bold))
    save("sauropod/energy", title + ", by the angle of its neck", 348, body)


def sauropod_species():
    """Six real animals with one heart and the neck straight up, next to the same tree."""
    meter, ground, slot = 7, 256, 104
    title = "Six sauropods, one heart each, neck straight up"
    body = [ANIMAL, text(0, 18, title, 16, bold=True), text(0, 38, "mean pressure at the heart in mmHg, and % of the energy at rest that the heart burns", gray=True),
            line(0, ground, 720, ground, "ref")]
    for i, row in enumerate(read("sauropod/species")):
        size, neck = (float(row["mass_t"]) / 20) ** (1 / 3), float(row["neck_m"])
        k, chest = meter / 28 * size, 74 + slot * i          # the body grows with the weight, and the neck has its own length
        y = ground - 108 * k
        css = "hi" if int(row["one_heart_mmhg"]) < 250 else "lo"
        body.append(f'<path class="{css}" transform="translate({num(chest)} {num(y)}) rotate(-90) scale({meter / 28 * neck / 8:.3f} {k:.3f})" d="{NECK}"/>')
        body.append(f'<g transform="translate({num(chest - 372 * k)} {num(ground - 408 * k)}) scale({k:.3f})">{BODY}</g>')
        top = min(y - neck * meter - 18, y - 40 * k)
        body.append(text(chest, top, f"{row['one_heart_mmhg']}", 15, bold=True, anchor="middle"))
        x = 52 + slot * i
        body += [text(x, ground + 18, row["species"], 11, bold=True, anchor="middle"),
                 text(x, ground + 34, f"{row['neck_m']} m, {row['mass_t']} t", 11, anchor="middle", gray=True),
                 text(x, ground + 54, f"{row['one_heart_percent']}%", 14, bold=True, anchor="middle")]
    small = meter / 18                                       # the same tree as in the other drawing
    body += [f'<g transform="translate(676 {ground}) scale({small:.3f})">{conifer(0, 0, 24 * 18, 0.95)}</g>', text(676, ground + 18, "typical conifer", 11, bold=True, anchor="middle"),
             text(676, ground + 34, "24 m or more", 11, anchor="middle", gray=True)]
    save("sauropod/species", title, ground + 64, body)


def sauropod():
    sauropod_necks()
    sauropod_energy()
    sauropod_snorkel()
    sauropod_species()


# Droplet


def droplet_tilt():
    """The same droplet on the same pillars, over air and sunk, each at the last tilt where it held."""
    title = "Same droplet, same pillars, same material"
    k, body = 92, [
        "<style>.water{fill:#3b82a6;opacity:.35;stroke:#3b82a6;stroke-width:1.5}@media (prefers-color-scheme:dark){.water{fill:#38bdf8;stroke:#38bdf8}}</style>",
        text(0, 18, title, 16, bold=True), text(0, 38, "the steepest slope where each one still holds, in my simulation", gray=True)]
    rows = read("droplet/shapes")
    for name, left, head, note in (("sitting", 0, "Sitting on air", "holds at 64°, lets go at 66°"), ("sunk", 345, "Sunk between the pillars", "still holds at 90°")):
        points = [(float(row["x"]), float(row["y"])) for row in rows if row["droplet"] == name]
        tilt = math.radians(next(int(row["tilt"]) for row in rows if row["droplet"] == name))
        middle = (min(x for x, _ in points) + max(x for x, _ in points)) / 2
        first = round(middle / 0.3)
        ox, oy = left + 105, 250

        def place(x, y):
            """Downhill is to the right and down."""
            x -= middle
            return ox + k * (x * math.cos(tilt) + y * math.sin(tilt)), oy + k * (x * math.sin(tilt) - y * math.cos(tilt))

        outline = []
        for i in range(first - 5, first + 6):                # pillars 0.15 wide, 0.2 tall, round corners of 0.04
            c = i * 0.3
            outline += [(c - 0.15, -0.2), (c - 0.075, -0.2)]
            outline += [(c - 0.035 - 0.04 * math.cos(a), -0.04 + 0.04 * math.sin(a)) for a in (0, math.pi / 4, math.pi / 2)]
            outline += [(c + 0.035 + 0.04 * math.sin(a), -0.04 + 0.04 * math.cos(a)) for a in (0, math.pi / 4, math.pi / 2)]
            outline += [(c + 0.075, -0.2), (c + 0.15, -0.2)]
        outline += [(outline[-1][0], -0.32), (outline[0][0], -0.32)]
        body += [curve([place(*p) for p in outline], "lo", "polygon"), curve([place(*p) for p in points], "water", "polygon"),
                 text(left + 200, 70, head, 14, bold=True), text(left + 200, 90, note, 13, gray=True)]
    save("droplet/tilt", title + ", sitting on air at 64 degrees and sunk between the pillars at 90 degrees", 420, body)


def droplet_codes():
    """The same resting droplet from DropS and from the new code."""
    title = "Two codes, one droplet"
    k, ox, ground = 125, 250, 300
    rows = read("droplet/flat")
    points = {code: [(float(row["x"]), float(row["y"])) for row in rows if row["code"] == code] for code in ("DropS", "new")}
    half = points["DropS"]
    points["DropS"] = half + [(-x, y) for x, y in reversed(half)]    # DropS computes one half
    body = ["<style>.wide{stroke:#a8a49a;fill:none;stroke-width:9}.thin{stroke:#0f766e;fill:none;stroke-width:2}@media (prefers-color-scheme:dark){.wide{stroke:#5d6664}.thin{stroke:#2dd4bf}}</style>",
            text(0, 18, title, 16, bold=True), text(0, 38, "a droplet on a flat surface, material of 139°, without gravity", gray=True),
            line(60, ground, 440, ground, "ref")]
    for code, css in (("DropS", "wide"), ("new", "thin")):
        body.append(curve([(ox + k * x, ground - k * y) for x, y in points[code]], css, "polygon"))
    body += [line(480, 150, 520, 150, "wide"), text(532, 155, "DropS, from my PhD", bold=True), text(532, 173, "height 1.82257", gray=True),
             line(480, 210, 520, 210, "thin"), text(532, 215, "the new small code", bold=True), text(532, 233, "height 1.82257", gray=True)]
    save("droplet/codes", title + ": the curves of DropS and of the new code are on top of each other", 322, body)


def droplet():
    droplet_tilt()
    droplet_codes()


POSTS = {
    "pentium-4": pentium_4, "dell-n5010": dell_n5010, "console-wars": console_wars, "ammonia": ammonia,
    "software-axis": software_axis, "foundation": foundation,
    "sauropod": sauropod, "droplet": droplet,
}

if __name__ == "__main__":
    for post in sys.argv[1:] or POSTS:
        if post not in POSTS:
            sys.exit(f"Unknown post: {post}. Choose from: {', '.join(POSTS)}")
        POSTS[post]()
