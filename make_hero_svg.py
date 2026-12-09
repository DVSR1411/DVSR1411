#!/usr/bin/env python3
"""Generate an animated GitHub profile banner using only the standard library."""

import argparse
import random
from html import escape
from pathlib import Path

WIDTH = 880
BASE_WIDTH = 640  # layout the artwork was drawn for
SHIFT = WIDTH - BASE_WIDTH
PLANET_NUDGE = -60  # moves only the planet (negative = left)
LEFT = 26
FONT_SIZE = 22
CHAR_WIDTH = 13
LINE_HEIGHT = 32
BASE_HEIGHT = 253  # height the artwork was drawn for
MAX_COLUMNS = 45


PROMPT = "#74e3e7"
COMMAND = "#eef6ff"
NAME = "#ffffff"
MUTED = "#9fb3c8"
COLUMN = "#7cc4ff"


def terminal_rows(handle, record):
    """Render `record` (list of (column, value) pairs) as expanded psql output."""
    key_width = max(len(key) for key, _ in record)
    line_width = key_width + 3 + max(len(value) for _, value in record)
    header = "-[ 1 RECORD ]"
    rows = [[(PROMPT, f"{handle}@etl:~$ ", False),
             (COMMAND, 'psql -xc "SELECT * FROM me;"', False)],
            [(MUTED, header.ljust(line_width, "-"), False)]]
    for index, (key, value) in enumerate(record):
        is_name = index == 0
        rows.append([
            (COLUMN, f"{key.ljust(key_width)} ", False),
            (MUTED, "| ", False),
            (NAME if is_name else COMMAND, value, is_name),
        ])
    for row in rows:
        width = sum(len(text) for _, text, _ in row)
        if width > MAX_COLUMNS:
            raise SystemExit(f"Line too long ({width} > {MAX_COLUMNS} chars): "
                             + "".join(text for _, text, _ in row))
    return rows


def render_svg(handle, record, seed):
    rows = terminal_rows(handle, record)
    height = max(250, 108 + len(rows) * LINE_HEIGHT)
    vscale = height / BASE_HEIGHT
    rng = random.Random(seed)
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg"
  width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}"
  role="img" aria-labelledby="title" font-family="Menlo, Consolas, monospace">
  <title id="title">{escape(record[0][1])} — developer terminal</title>
  <defs>
    <linearGradient id="background" x2="0" y2="1">
      <stop stop-color="#1a1650"/>
      <stop offset=".45" stop-color="#0f2f74"/>
      <stop offset=".8" stop-color="#0b4f7a"/>
      <stop offset="1" stop-color="#0c6676"/>
    </linearGradient>
    <radialGradient id="planet" cx=".34" cy=".30" r=".75">
      <stop stop-color="#5fb8ff"/>
      <stop offset=".6" stop-color="#3a8be0"/>
      <stop offset="1" stop-color="#2f78cf"/>
    </radialGradient>
    <radialGradient id="aurora-violet" cx=".5" cy=".5" r=".5">
      <stop stop-color="#b48cff" stop-opacity=".6"/>
      <stop offset="1" stop-color="#7b4fd6" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="aurora-a" x2="1">
      <stop stop-color="#22d3ee" stop-opacity="0"/>
      <stop offset=".35" stop-color="#22d3ee" stop-opacity=".35"/>
      <stop offset=".65" stop-color="#2cf5a0" stop-opacity=".7"/>
      <stop offset="1" stop-color="#2cf5a0" stop-opacity=".15"/>
    </linearGradient>
    <linearGradient id="aurora-b" x2="1">
      <stop stop-color="#1fb6e8" stop-opacity="0"/>
      <stop offset=".5" stop-color="#1fd1d8" stop-opacity=".4"/>
      <stop offset="1" stop-color="#3cf0b0" stop-opacity=".3"/>
    </linearGradient>
    <filter id="aurora-blur" x="-10%" y="-50%" width="120%" height="200%">
      <feGaussianBlur stdDeviation="14"/>
    </filter>
    <clipPath id="earth-clip"><circle r="22"/></clipPath>
    <clipPath id="orbit-back"><rect x="-70" y="-40" width="140" height="40"/></clipPath>
    <clipPath id="orbit-front"><rect x="-70" y="0" width="140" height="40"/></clipPath>
    <g id="rocket">
      <path d="M-5 0 L-11 -4 L-11 4 Z" fill="#5eead4">
        <animate attributeName="opacity" values="1;.4;1" dur=".3s" repeatCount="indefinite"/>
      </path>
      <path d="M-3 -2 L-7 -5 L-7 -1 Z M-3 2 L-7 5 L-7 1 Z" fill="#8b5cf6"/>
      <path d="M-5 -2.2 L2 -2.2 Q7 0 2 2.2 L-5 2.2 Z" fill="#f4f7fb"/>
      <circle r="1.1" fill="#4aa8ff"/>
    </g>
  </defs>
  <style>
    @media (prefers-reduced-motion: reduce) {{
      .typed {{ clip-path: none; }}
      .motion {{ display: none; }}
    }}
  </style>
  <rect x=".5" y=".5" width="{WIDTH - 1}" height="{height - 1}" rx="15"
        fill="url(#background)" stroke="#3fb8c9"/>
  <g filter="url(#aurora-blur)">
    <ellipse cx="{500 + SHIFT}" cy="{round(110 * vscale)}" rx="170" ry="90" fill="url(#aurora-violet)">
      <animate class="motion" attributeName="opacity" values=".8;1;.8" dur="10s" repeatCount="indefinite"/>
    </ellipse>
    <g transform="translate({WIDTH} 0) scale({-WIDTH / BASE_WIDTH:.6f} {vscale:.6f})" opacity=".8">
    <path d="M160 200 C260 150 340 180 430 130 S580 60 640 70 L640 140 C560 150 480 210 380 215 S230 225 160 200 Z"
          fill="url(#aurora-a)">
      <animateTransform class="motion" attributeName="transform" type="translate"
                        values="0 0;0 -8;0 0" dur="9s" repeatCount="indefinite"/>
    </path>
    <path d="M260 120 C360 90 460 110 640 40 L640 80 C500 130 400 140 260 150 Z"
          fill="url(#aurora-b)">
      <animateTransform class="motion" attributeName="transform" type="translate"
                        values="0 0;0 10;0 0" dur="11s" repeatCount="indefinite"/>
    </path>
    </g>
  </g>
  <path d="M1 41H{WIDTH - 1}" stroke="#3fb8c9" opacity=".5"/>
  <circle cx="23" cy="21" r="4" fill="#ff5f57"/>
  <circle cx="38" cy="21" r="4" fill="#febc2e"/>
  <circle cx="53" cy="21" r="4" fill="#28c840"/>
  <text x="{WIDTH // 2}" y="26" text-anchor="middle" fill="#a8e6dc"
        font-size="14">{escape(handle)} / terminal</text>''']

    for index in range(42):
        x = rng.randint(12, WIDTH - 12)
        y = rng.randint(48, height - 12)
        radius = rng.choice((0.6, 0.9, 1.2))
        if index % 4 == 0:
            duration = rng.uniform(2.4, 5)
            parts.append(f'''  <circle class="motion" cx="{x}" cy="{y}" r="{radius}" fill="#ffffff">
    <animate attributeName="opacity" values=".22;.68;.22" dur="{duration:.2f}s" repeatCount="indefinite"/>
  </circle>''')
        else:
            parts.append(f'  <circle cx="{x}" cy="{y}" r="{radius}" fill="#ffffff" opacity=".23"/>')

    parts.append(f'''  <g transform="translate({565 + SHIFT + PLANET_NUDGE} {round(110 * vscale)}) rotate(-22)">
    <path d="M-48 0 A48 17 0 0 1 48 0" fill="none" stroke="#74e3e7" stroke-width="1.2" opacity=".75"/>
    <g clip-path="url(#orbit-back)" class="motion">
      <g><use href="#rocket"/>
        <animateMotion path="M48 0 A48 17 0 1 1 -48 0 A48 17 0 1 1 48 0"
                       rotate="auto" dur="7s" repeatCount="indefinite"/>
      </g>
    </g>
    <circle r="22" fill="url(#planet)"/>
    <g clip-path="url(#earth-clip)" fill="#4caf6a">
      <path d="M-14 -14 C-8 -19 0 -17 -2 -10 C-4 -5 -10 -4 -12 1 C-16 -2 -20 -8 -14 -14 Z"/>
      <path d="M4 -4 C10 -8 17 -6 16 0 C15 6 10 8 8 14 C4 10 2 4 4 -4 Z"/>
      <path d="M-10 8 C-6 6 -2 10 -5 15 C-9 14 -12 11 -10 8 Z"/>
    </g>
    <circle r="22" fill="none" stroke="#bfe6ff" opacity=".25"/>
    <path d="M-48 0 A48 17 0 0 0 48 0" fill="none" stroke="#74e3e7" stroke-width="1.2" opacity=".75"/>
    <g clip-path="url(#orbit-front)" class="motion">
      <g><use href="#rocket"/>
        <animateMotion path="M48 0 A48 17 0 1 1 -48 0 A48 17 0 1 1 48 0"
                       rotate="auto" dur="7s" repeatCount="indefinite"/>
      </g>
    </g>
  </g>''')

    start = 0.25
    for index, row in enumerate(rows):
        y = 82 + index * LINE_HEIGHT
        chars = sum(len(text) for _, text, _ in row)
        length = CHAR_WIDTH * chars
        duration = max(0.22, chars * 0.027)
        spans = "".join(
            '<tspan fill="{}"{}>{}</tspan>'.format(
                color, ' font-weight="bold"' if bold else "", escape(text))
            for color, text, bold in row
        )
        end = start + duration
        parts.append(f'''  <clipPath id="line-{index}">
    <rect x="{LEFT}" y="{y - 23}" width="{length + 3}" height="{LINE_HEIGHT}">
      <animate attributeName="width" values="0;0;{length + 3}"
               keyTimes="0;{start / end:.6f};1" dur="{end:.6f}s" fill="freeze"/>
    </rect>
  </clipPath>
  <text class="typed" clip-path="url(#line-{index})" x="{LEFT}" y="{y}"
        font-size="{FONT_SIZE}" textLength="{length}"
        lengthAdjust="spacingAndGlyphs" xml:space="preserve">{spans}</text>
  <rect class="motion" x="{LEFT}" y="{y - 18}" width="11" height="22" fill="#7dffb3" opacity="0">
    <set attributeName="opacity" to=".9" begin="{start:.6f}s" dur="{duration:.6f}s"/>
    <animate attributeName="x" from="{LEFT}" to="{LEFT + length}"
             begin="{start:.6f}s" dur="{duration:.6f}s"/>
  </rect>''')
        start = end + 0.12

    cursor_y = 82 + len(rows) * LINE_HEIGHT - 18
    parts.append(f'''  <rect class="motion" x="{LEFT}" y="{cursor_y}" width="11" height="22" fill="#7dffb3" opacity="0">
    <animate attributeName="opacity" values="1;0" calcMode="discrete"
             begin="{start:.6f}s" dur="1s" repeatCount="indefinite"/>
  </rect>
</svg>''')
    return "\n".join(parts) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path, default=Path("hero.svg"))
    parser.add_argument("--handle", default="dvsr1411")
    parser.add_argument("--name", default="D.V.Sathwik Reddy")
    parser.add_argument("--role", default="Project Engineer @ C-DAC")
    parser.add_argument("--builds", default="Data Pipelines on the Cloud")
    parser.add_argument("--status", default="Always Learning, Always Tinkering")
    parser.add_argument("--seed", type=int, default=17, help="Change the star layout")
    args = parser.parse_args()

    record = [
        ("name", args.name),
        ("role", args.role),
        ("builds", args.builds),
        ("status", args.status),
    ]
    svg = render_svg(args.handle, record, args.seed)
    args.output.write_text(svg, encoding="utf-8")
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
