#!/usr/bin/env python3
"""Generate the darkoperatingsystem brand kit.

Writes outlined SVGs, PNG renders, favicons, category icons and the profile
README assets from one set of geometry and one palette.

Usage:
    python3 scripts/build_brand.py           # regenerate everything
    python3 scripts/build_brand.py --check   # verify the kit on disk

Needs Inkscape >= 1.0 (text-to-path and rasterizing), ImageMagick (`magick`,
for favicon.ico and size checks) and the IBM Plex Sans / IBM Plex Mono fonts.
"""
from __future__ import annotations

import argparse
import math
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / "brand"
PROFILE_ASSETS = ROOT / "profile" / "assets"

C = {
    "void": "#05070a",
    "obsidian": "#0a0e16",
    "panel": "#0c121d",
    "line": "#1f2937",
    "grid": "#131b26",
    "cyan": "#00f2fe",
    "blue": "#4facfe",
    "violet": "#7928ca",
    "magenta": "#ff007f",
    "amber": "#ffb100",
    "green": "#00e676",
    "text": "#e6edf3",
    "muted": "#8b98a9",
    "paper": "#f6f8fa",
    "paper_grid": "#e3e8ef",
    "ink": "#0b1220",
    "ink_muted": "#4b5563",
    "ink_accent": "#0369a1",
}
SANS = "IBM Plex Sans"
MONO = "IBM Plex Mono"

TITLE = "DARK OPERATING SYSTEM"
TAGLINE = "Prose spec in. Tested, reviewable branch out."
ORG_URL = "github.com/darkoperatingsystem"


# --------------------------------------------------------------------------- geometry

def polar(r: float, deg: float) -> tuple[float, float]:
    a = math.radians(deg)
    return r * math.cos(a), r * math.sin(a)


def hex_points(r: float, rot: float = -90.0) -> str:
    return " ".join("%.2f,%.2f" % polar(r, rot + 60 * i) for i in range(6))


def defs(glow: float = 8.0) -> str:
    return f"""<defs>
  <linearGradient id="spectrum" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{C['cyan']}"/>
    <stop offset=".5" stop-color="{C['blue']}"/>
    <stop offset="1" stop-color="{C['violet']}"/>
  </linearGradient>
  <linearGradient id="spectrumH" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{C['cyan']}"/>
    <stop offset=".5" stop-color="{C['blue']}"/>
    <stop offset="1" stop-color="{C['violet']}"/>
  </linearGradient>
  <radialGradient id="corona" cx=".5" cy=".5" r=".5">
    <stop offset=".55" stop-color="{C['cyan']}"/>
    <stop offset="1" stop-color="{C['blue']}"/>
  </radialGradient>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{C['void']}"/>
    <stop offset=".55" stop-color="{C['panel']}"/>
    <stop offset="1" stop-color="{C['void']}"/>
  </linearGradient>
  <radialGradient id="halo" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="{C['blue']}" stop-opacity=".22"/>
    <stop offset="1" stop-color="{C['blue']}" stop-opacity="0"/>
  </radialGradient>
  <filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
    <feGaussianBlur stdDeviation="{glow}" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
    <path d="M32 0H0V32" fill="none" stroke="{C['grid']}" stroke-width="1"/>
  </pattern>
  <pattern id="gridLight" width="32" height="32" patternUnits="userSpaceOnUse">
    <path d="M32 0H0V32" fill="none" stroke="{C['paper_grid']}" stroke-width="1"/>
  </pattern>
</defs>"""


def mark(variant: str = "full", mono: str | None = None) -> str:
    """The emblem in a 512-unit box centred on (0, 0).

    variant "full": shield, inner rim, plan spokes, eclipsed core, indicator.
    variant "small": heavier strokes and no spokes, for 16-48 px.
    mono: a single colour for one-colour versions (transparent interior).
    """
    small = variant == "small"
    stroke = mono or "url(#spectrum)"
    glow = "" if (mono or small) else ' filter="url(#glow)"'
    hex_fill = "none" if mono else C["obsidian"]
    out = [
        f'<polygon points="{hex_points(196)}" fill="{hex_fill}" stroke="{stroke}" '
        f'stroke-width="{30 if small else 16}" stroke-linejoin="round"{glow}/>'
    ]
    if not small:
        if not mono:
            out.append(f'<polygon points="{hex_points(170)}" fill="none" stroke="{C["line"]}" stroke-width="3"/>')
        out.append(f'<circle r="104" fill="none" stroke="{mono or C["blue"]}" stroke-width="4" stroke-opacity=".45"/>')
        for deg in (-30, 90, 210):
            x1, y1 = polar(104, deg)
            x2, y2 = polar(146, deg)
            out.append(
                f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
                f'stroke="{mono or C["blue"]}" stroke-width="12" stroke-linecap="round"/>'
            )
            node_fill = "none" if mono else C["obsidian"]
            out.append(
                f'<circle cx="{x2:.2f}" cy="{y2:.2f}" r="15" fill="{node_fill}" '
                f'stroke="{mono or C["cyan"]}" stroke-width="8"/>'
            )
    r = 96 if small else 82
    ox, oy = (26, -20) if small else (17, -13)
    cut = r - (2 if small else 1)
    out.append(
        f'<mask id="eclipse" maskUnits="userSpaceOnUse" x="-256" y="-256" width="512" height="512">'
        f'<rect x="-256" y="-256" width="512" height="512" fill="#fff"/>'
        f'<circle cx="{ox}" cy="{oy}" r="{cut}" fill="#000"/></mask>'
    )
    core_glow = "" if (mono or small) else ' filter="url(#glow)"'
    out.append(f'<g mask="url(#eclipse)"{core_glow}><circle r="{r}" fill="{mono or "url(#corona)"}"/></g>')
    out.append(f'<circle cx="{ox}" cy="{oy}" r="{18 if small else 12}" fill="{mono or C["magenta"]}"{core_glow}/>')
    return "\n".join(out)


def place(content: str, x: float, y: float, scale: float) -> str:
    return f'<g transform="translate({x:.2f} {y:.2f}) scale({scale:.4f})">\n{content}\n</g>'


def svg(w: int, h: int, body: str, glow: float = 8.0) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n'
        f"{defs(glow)}\n{body}\n</svg>\n"
    )


def text(x, y, s, size, *, family=SANS, weight=400, fill=C["text"], anchor="start", spacing=0.0) -> str:
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{spacing}">{s}</text>'
    )


# --------------------------------------------------------------------------- compositions

def background(w: int, h: int, theme: str, rx: int = 0) -> str:
    if theme == "light":
        return (
            f'<rect width="{w}" height="{h}" rx="{rx}" fill="{C["paper"]}"/>'
            f'<rect width="{w}" height="{h}" rx="{rx}" fill="url(#gridLight)"/>'
        )
    return (
        f'<rect width="{w}" height="{h}" rx="{rx}" fill="url(#bg)"/>'
        f'<rect width="{w}" height="{h}" rx="{rx}" fill="url(#grid)" opacity=".7"/>'
    )


def palette(theme: str) -> dict[str, str]:
    if theme == "light":
        return {"text": C["ink"], "muted": C["ink_muted"], "accent": C["ink_accent"]}
    return {"text": C["text"], "muted": C["muted"], "accent": C["cyan"]}


def avatar() -> str:
    body = background(512, 512, "dark")
    body += '<circle cx="256" cy="256" r="230" fill="url(#halo)"/>'
    body += place(mark(), 256, 256, 0.80)
    return svg(512, 512, body)


def favicon() -> str:
    body = f'<rect width="512" height="512" rx="104" fill="{C["void"]}"/>'
    body += place(mark("small"), 256, 256, 0.95)
    return svg(512, 512, body)


def mark_only(mono: str | None = None) -> str:
    return svg(512, 512, place(mark(mono=mono), 256, 256, 1.0))


def banner(theme: str) -> str:
    w, h = 1500, 500
    p = palette(theme)
    body = background(w, h, theme)
    if theme == "dark":
        body += '<ellipse cx="250" cy="250" rx="240" ry="240" fill="url(#halo)"/>'
    body += place(mark(), 250, 250, 0.78)
    body += text(470, 205, TITLE, 60, weight=700, fill=p["text"], spacing=5)
    body += '<rect x="472" y="232" width="180" height="6" rx="3" fill="url(#spectrumH)"/>'
    body += text(470, 300, TAGLINE, 34, fill=p["muted"])
    body += (
        f'<text x="470" y="370" font-family="{MONO}" font-size="24">'
        f'<tspan fill="{p["accent"]}">$ darkos make --from spec.md</tspan>'
        f'<tspan dx="30" fill="{p["muted"]}">budgets · gates · human merge</tspan></text>'
    )
    return svg(w, h, body)


def social_preview() -> str:
    w, h = 1280, 640
    p = palette("dark")
    body = background(w, h, "dark")
    body += '<ellipse cx="640" cy="225" rx="230" ry="230" fill="url(#halo)"/>'
    body += place(mark(), 640, 225, 0.62)
    body += text(640, 445, TITLE, 56, weight=700, fill=p["text"], anchor="middle", spacing=5)
    body += '<rect x="560" y="470" width="160" height="5" rx="2.5" fill="url(#spectrumH)"/>'
    body += text(640, 530, TAGLINE, 30, fill=p["muted"], anchor="middle")
    body += text(640, 590, ORG_URL, 22, family=MONO, fill=p["accent"], anchor="middle")
    return svg(w, h, body)


def wordmark(theme: str) -> str:
    w, h = 1200, 300
    p = palette(theme)
    body = place(mark(), 150, 150, 0.56)
    body += text(300, 140, TITLE, 54, weight=700, fill=p["text"], spacing=4)
    body += text(302, 200, "darkos · dark software factory OS", 26, family=MONO, fill=p["muted"])
    return svg(w, h, body)


def email_signature(theme: str) -> str:
    w, h = 600, 160
    p = palette(theme)
    body = background(w, h, theme, rx=14)
    body += place(mark(), 80, 80, 0.30)
    body += f'<rect x="160" y="40" width="4" height="80" rx="2" fill="url(#spectrum)"/>'
    body += text(184, 76, "Dark Operating System", 30, weight=700, fill=p["text"])
    body += text(185, 110, ORG_URL, 17, family=MONO, fill=p["accent"])
    return svg(w, h, body, glow=5)


# --------------------------------------------------------------------------- category icons (64x64)

ICON_GLYPHS: dict[str, tuple[str, str]] = {
    "core": ("darkos core", f"""
<polygon points="{' '.join('%.2f,%.2f' % (32 + x, 32 + y) for x, y in (polar(17, -90 + 60 * i) for i in range(6)))}"
 fill="none" stroke="url(#spectrum)" stroke-width="3" stroke-linejoin="round"/>
<circle cx="32" cy="32" r="7" fill="none" stroke="{C['cyan']}" stroke-width="2.5"/>
<circle cx="34.5" cy="29.5" r="2.5" fill="{C['magenta']}"/>"""),
    "darklang": ("DarkLang invariants", f"""
<path d="M22 18V46M22 32H44" stroke="{C['blue']}"/>
<path d="M36 25L44 32L36 39" stroke="{C['cyan']}"/>"""),
    "plan": ("dependency-aware plans", f"""
<path d="M18 22L32 32L46 22M18 42L32 32L46 42" stroke="{C['blue']}"/>
<g fill="{C['obsidian']}" stroke="{C['cyan']}"><circle cx="18" cy="22" r="4"/><circle cx="18" cy="42" r="4"/>
<circle cx="46" cy="22" r="4"/><circle cx="46" cy="42" r="4"/></g>
<circle cx="32" cy="32" r="4.5" fill="{C['magenta']}" stroke="none"/>"""),
    "steer": ("live steering", f"""
<circle cx="32" cy="32" r="16" stroke="{C['blue']}"/>
<path d="M41 23L35.5 35.5L23 41L28.5 28.5Z" fill="{C['cyan']}" stroke="{C['cyan']}"/>
<circle cx="32" cy="32" r="2" fill="{C['obsidian']}" stroke="none"/>"""),
    "verify": ("gates and verification", f"""
<path d="M32 14L46 19V31C46 40 40 46 32 50C24 46 18 40 18 31V19Z" stroke="{C['blue']}"/>
<path d="M25 32L30 37L40 26" stroke="{C['green']}"/>"""),
    "supply": ("SBOM and signing", f"""
<path d="M32 14L47 22V40L32 48L17 40V22Z" stroke="{C['blue']}"/>
<path d="M17 22L32 30L47 22M32 30V48" stroke="{C['cyan']}"/>"""),
    "mesh": ("fleet and mesh", f"""
<path d="M32 17L47 44H17Z" stroke="{C['blue']}"/>
<path d="M32 17V35M47 44L32 35M17 44L32 35" stroke="{C['blue']}" stroke-opacity=".6"/>
<g fill="{C['obsidian']}" stroke="{C['cyan']}"><circle cx="32" cy="17" r="4"/><circle cx="47" cy="44" r="4"/>
<circle cx="17" cy="44" r="4"/></g>
<circle cx="32" cy="35" r="3.5" fill="{C['magenta']}" stroke="none"/>"""),
    "ship": ("human-merged branches", f"""
<path d="M22 22V42M42 34C42 44 34 46 26 46" stroke="{C['blue']}"/>
<g fill="{C['obsidian']}" stroke="{C['cyan']}"><circle cx="22" cy="18" r="4"/><circle cx="42" cy="30" r="4"/></g>
<circle cx="22" cy="46" r="4" fill="{C['green']}" stroke="{C['green']}"/>"""),
    "sandbox": ("sandboxed agents", f"""
<rect x="15" y="18" width="34" height="28" rx="5" stroke="{C['blue']}" stroke-dasharray="5 3.5"/>
<path d="M22 28L27 32L22 36" stroke="{C['cyan']}"/>
<path d="M31 37H41" stroke="{C['magenta']}"/>"""),
    "budget": ("run budgets", f"""
<path d="M18 42A16 16 0 1 1 46 42" stroke="{C['blue']}"/>
<path d="M32 38L40 25" stroke="{C['amber']}"/>
<circle cx="32" cy="38" r="3" fill="{C['amber']}" stroke="none"/>"""),
}


def icon(name: str) -> str:
    _, glyph = ICON_GLYPHS[name]
    body = (
        f'<rect x="4" y="4" width="56" height="56" rx="12" fill="#070d1c" stroke="{C["cyan"]}" stroke-width="2" '
        f'stroke-opacity=".55"/>'
        f'<g fill="none" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">{glyph}</g>'
    )
    return svg(64, 64, body, glow=2)


# --------------------------------------------------------------------------- outputs

# name -> (builder, list of PNG (width, height, filename))
OUTPUTS = {
    "avatar": (avatar, [(1024, 1024, "avatar-1024.png"), (500, 500, "avatar-500.png"), (2048, 2048, "gravatar-2048.png")]),
    "favicon": (favicon, [(16, 16, "favicon-16.png"), (32, 32, "favicon-32.png"), (48, 48, "favicon-48.png"),
                          (180, 180, "apple-touch-icon.png"), (192, 192, "icon-192.png"), (512, 512, "icon-512.png")]),
    "mark": (lambda: mark_only(), [(512, 512, "mark-512.png")]),
    "mark-white": (lambda: mark_only("#ffffff"), [(512, 512, "mark-white-512.png")]),
    "mark-black": (lambda: mark_only(C["ink"]), [(512, 512, "mark-black-512.png")]),
    "banner-dark": (lambda: banner("dark"), [(1500, 500, "banner-dark.png"), (3000, 1000, "banner-dark@2x.png")]),
    "banner-light": (lambda: banner("light"), [(1500, 500, "banner-light.png"), (3000, 1000, "banner-light@2x.png")]),
    "social-preview": (social_preview, [(1280, 640, "social-preview.png")]),
    "wordmark-dark": (lambda: wordmark("dark"), [(1200, 300, "wordmark-on-dark.png")]),
    "wordmark-light": (lambda: wordmark("light"), [(1200, 300, "wordmark-on-light.png")]),
    "email-signature-dark": (lambda: email_signature("dark"),
                             [(600, 160, "email-signature-dark.png"), (1200, 320, "email-signature-dark@2x.png")]),
    "email-signature-light": (lambda: email_signature("light"),
                              [(600, 160, "email-signature-light.png"), (1200, 320, "email-signature-light@2x.png")]),
}

PROFILE_COPIES = [
    "png/banner-dark.png", "png/banner-light.png", "png/social-preview.png",
    *[f"icons/icon-{n}.svg" for n in ICON_GLYPHS],
]


def inkscape(args: list[str]) -> None:
    subprocess.run(["inkscape", *args], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def outline(raw: str, dest: Path) -> None:
    """Write `raw` to `dest` with all text converted to paths (no font dependency)."""
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as fh:
        fh.write(raw)
        tmp = Path(fh.name)
    try:
        inkscape([str(tmp), "--export-text-to-path", "--export-plain-svg", f"--export-filename={dest}"])
    finally:
        tmp.unlink(missing_ok=True)


def render(src: Path, w: int, h: int, dest: Path) -> None:
    inkscape([str(src), "--export-type=png", f"--export-filename={dest}", f"--export-width={w}", f"--export-height={h}"])


def build() -> None:
    for sub in ("svg", "png", "icons"):
        d = BRAND / sub
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir(parents=True)
    for name, (builder, pngs) in OUTPUTS.items():
        dest = BRAND / "svg" / f"{name}.svg"
        outline(builder(), dest)
        for w, h, fname in pngs:
            render(dest, w, h, BRAND / "png" / fname)
        print(f"built {name}")
    for name in ICON_GLYPHS:
        dest = BRAND / "icons" / f"icon-{name}.svg"
        outline(icon(name), dest)
        render(dest, 128, 128, BRAND / "icons" / f"icon-{name}.png")
    print(f"built {len(ICON_GLYPHS)} icons")
    shutil.copy(BRAND / "svg" / "favicon.svg", BRAND / "favicon.svg")
    subprocess.run(
        ["magick", *(str(BRAND / "png" / f"favicon-{s}.png") for s in (16, 32, 48)), str(BRAND / "favicon.ico")],
        check=True,
    )
    shutil.rmtree(PROFILE_ASSETS, ignore_errors=True)
    for rel in PROFILE_COPIES:
        dest = PROFILE_ASSETS / Path(rel).name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(BRAND / rel, dest)
    print(f"copied {len(PROFILE_COPIES)} files to {PROFILE_ASSETS.relative_to(ROOT)}")


def check() -> int:
    errors: list[str] = []
    expected: list[tuple[Path, int, int]] = []
    for name, (_, pngs) in OUTPUTS.items():
        if not (BRAND / "svg" / f"{name}.svg").is_file():
            errors.append(f"missing brand/svg/{name}.svg")
        expected += [(BRAND / "png" / f, w, h) for w, h, f in pngs]
    expected += [(BRAND / "icons" / f"icon-{n}.png", 128, 128) for n in ICON_GLYPHS]
    for path, w, h in expected:
        if not path.is_file():
            errors.append(f"missing {path.relative_to(ROOT)}")
            continue
        got = subprocess.run(["magick", "identify", "-format", "%w %h", str(path)],
                             capture_output=True, text=True, check=True).stdout.split()
        if got != [str(w), str(h)]:
            errors.append(f"{path.relative_to(ROOT)} is {'x'.join(got)}, expected {w}x{h}")
    for svg_path in BRAND.rglob("*.svg"):
        body = svg_path.read_text()
        if re.search(r"<image\b|@import|<text\b", body):
            errors.append(f"{svg_path.relative_to(ROOT)} has <image>, @import or unoutlined <text>")
        for url in re.findall(r'(?:href|src)="(https?://[^"]+)"', body):
            errors.append(f"{svg_path.relative_to(ROOT)} references external {url}")
    for rel in PROFILE_COPIES:
        if not (PROFILE_ASSETS / Path(rel).name).is_file():
            errors.append(f"missing profile/assets/{Path(rel).name}")
    for p in ("favicon.ico", "favicon.svg"):
        if not (BRAND / p).is_file():
            errors.append(f"missing brand/{p}")
    for e in errors:
        print(f"FAIL {e}")
    print("brand kit ok" if not errors else f"{len(errors)} problem(s)")
    return 1 if errors else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="verify the generated kit instead of building it")
    args = ap.parse_args()
    if args.check:
        return check()
    build()
    return check()


if __name__ == "__main__":
    sys.exit(main())
