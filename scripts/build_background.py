"""Render the Background section from background.json.

Writes light and dark SVGs for experience and education panels
and a tech-stack logo grid, styled like the open-source cards (update_oss.py).
Logos and icons are embedded, because GitHub's image proxy won't load images
an SVG references. Run it after editing background.json; no network needed.
"""

import base64
import json
import re
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from update_oss import THEMES  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "background.json").read_text())
ASSETS = ROOT / "assets"
ICONS = ASSETS / "icons"
WIDTH = 840
FONT = "text{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif}"
TILE = {"light": "#f6f8fa", "dark": "#161b22"}
FALLBACK_COLOR = {"aws": "#232F3E", "openai": "#000000", "opencode": "#000000"}


def frame(height, theme, body, label, style):
    t = THEMES[theme]
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" '
        f'role="img" aria-label="{escape(label)}"><style>{FONT}{style}</style>'
        f'<rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>'
        f"{body}</svg>\n"
    )


def logo_node(path, cx, cy, size, ring, theme, clip):
    """A logo on a white rounded tile, framed by a ring (accent for current roles)."""
    t = THEMES[theme]
    kind = "image/svg+xml" if path.endswith(".svg") else "image/png"
    data = base64.b64encode((ROOT / path).read_bytes()).decode()
    half, inner = size / 2 + 4, size / 2
    return (
        f'<rect x="{cx - half}" y="{cy - half}" width="{2 * half}" height="{2 * half}" rx="{half / 2:.0f}" fill="{t["bg"]}" stroke="{ring}" stroke-width="2"/>'
        f'<clipPath id="{clip}"><rect x="{cx - inner}" y="{cy - inner}" width="{size}" height="{size}" rx="{inner / 2:.0f}"/></clipPath>'
        f'<rect x="{cx - inner}" y="{cy - inner}" width="{size}" height="{size}" rx="{inner / 2:.0f}" fill="#ffffff"/>'
        f'<image href="data:{kind};base64,{data}" x="{cx - inner + 2}" y="{cy - inner + 2}" width="{size - 4}" height="{size - 4}" clip-path="url(#{clip})"/>'
    )


GLYPHS = {
    # 24x24 line glyphs for sub-entries that share their parent's logo (e.g. two tracks of one degree)
    "chart": '<path d="M4 20h16"/><path d="M7 16v-5"/><path d="M12 16V7"/><path d="M17 16v-8"/>',
    "code": '<path d="m9 8-4 4 4 4"/><path d="m15 8 4 4-4 4"/><path d="m13.5 6-3 12"/>',
}


def glyph_node(name, cx, cy, size, ring, theme):
    """A line glyph on the same tile as logo_node, in the accent colour."""
    t = THEMES[theme]
    half = size / 2 + 4
    g = size - 8
    return (
        f'<rect x="{cx - half}" y="{cy - half}" width="{2 * half}" height="{2 * half}" rx="{half / 2:.0f}" fill="{t["bg"]}" stroke="{ring}" stroke-width="2"/>'
        f'<svg x="{cx - g / 2}" y="{cy - g / 2}" width="{g}" height="{g}" viewBox="0 0 24 24" fill="none" stroke="{t["accent"]}" '
        f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{GLYPHS[name]}</svg>'
    )


POINT_STYLE = "text"  # "dots", "chips" or "text"


def bullets(x, y, points, theme):
    """One line of points under a role, as accent dots, outlined chips or plain middot-separated text."""
    t = THEMES[theme]
    if not points:
        return ""
    if POINT_STYLE == "chips":
        out, cx = [], x
        for p in points:
            w = 16 + 6.3 * len(p)
            out.append(
                f'<rect x="{cx:.0f}" y="{y - 13}" width="{w:.0f}" height="19" rx="9.5" fill="{t["bg"]}" stroke="{t["border"]}"/>'
                f'<text x="{cx + w / 2:.0f}" y="{y}" class="pts" fill="{t["muted"]}" text-anchor="middle">{escape(p)}</text>'
            )
            cx += w + 6
        return "".join(out)
    if POINT_STYLE == "text":
        return f'<text x="{x}" y="{y}" class="pts" fill="{t["muted"]}">{escape("  ·  ".join(points))}</text>'
    spans = "".join(
        f'<tspan fill="{t["accent"]}" dx="{0 if k == 0 else 14}">•</tspan><tspan dx="6">{escape(p)}</tspan>'
        for k, p in enumerate(points)
    )
    return f'<text x="{x}" y="{y}" class="pts" fill="{t["muted"]}">{spans}</text>'


def section(items, theme, label):
    """Resume-style rows: logo, role and organisation on the left; dates and place on the right.

    An entry's "children" (roles held through it, such as client engagements) sit beneath it
    in a tinted inset, indented under its text. Entries are separated by thin dividers.
    """
    t = THEMES[theme]
    pad, logo, text_x, right_x = 22, 44, 84, WIDTH - 24
    lx = pad + logo / 2 - 2  # x of the rail that joins the logos
    body, lines, nodes, y = [], [], [], pad
    for i, it in enumerate(items):
        if i:
            body.append(f'<line x1="{text_x}" y1="{y - 14}" x2="{WIDTH - pad}" y2="{y - 14}" stroke="{t["border"]}"/>')
        ring = t["accent"] if it.get("current") else t["border"]
        nodes.append(y + logo / 2 - 4)
        body.append(
            logo_node(it["logo"], lx, y + logo / 2 - 4, 36, ring, theme, f"c-{theme}-{label[:3]}-{i}")
            + f'<text x="{text_x}" y="{y + 12}" class="role" fill="{t["text"]}">{escape(it["role"])}</text>'
            f'<text x="{text_x}" y="{y + 31}" class="org" fill="{t["accent"]}">{escape(it["org"])}</text>'
            f'<text x="{right_x}" y="{y + 12}" class="when" fill="{t["text"]}" text-anchor="end">{escape(it["when"])}</text>'
            f'<text x="{right_x}" y="{y + 31}" class="where" fill="{t["muted"]}" text-anchor="end">{escape(it.get("where", ""))}</text>'
            + bullets(text_x, y + 51, it.get("points"), theme)
        )
        y += 72 if it.get("points") else 54
        children = it.get("children", [])
        if children:
            row, inset = 56, 10
            h = inset * 2 + row * len(children) - 10
            body.append(f'<rect x="{text_x - 12}" y="{y}" width="{WIDTH - text_x - 2}" height="{h}" rx="10" fill="{TILE[theme]}" stroke="{t["border"]}"/>')
            cy = y + inset
            for j, ch in enumerate(children):
                ring = t["accent"] if ch.get("current") else t["border"]
                elbow_y = cy + 16
                lines.append(
                    f'<path d="M{lx} {elbow_y - 16} Q{lx} {elbow_y} {lx + 16} {elbow_y} L{text_x - 3} {elbow_y}" '
                    f'fill="none" stroke="{t["border"]}" stroke-width="2"/>'
                )
                nodes.append(elbow_y - 16)
                body.append(
                    (
                        glyph_node(ch["glyph"], text_x + 12, cy + 16, 26, ring, theme)
                        if "glyph" in ch
                        else logo_node(ch["logo"], text_x + 12, cy + 16, 26, ring, theme, f"c-{theme}-{label[:3]}-{i}-{j}")
                    )
                    + f'<text x="{text_x + 40}" y="{cy + 13}" class="crole" fill="{t["text"]}">{escape(ch["role"])}</text>'
                    + bullets(text_x + 40, cy + 32, ch.get("points"), theme)
                    + f'<text x="{right_x - 14}" y="{cy + 13}" class="cwhen" fill="{t["muted"]}" text-anchor="end">'
                    f'{escape(" · ".join(filter(None, [ch.get("when", ""), ch.get("where", "")])))}</text>'
                )
                cy += row
            y += h + 14
        y += 28
    if len(nodes) > 1:
        lines.insert(0, f'<line x1="{lx}" y1="{nodes[0]}" x2="{lx}" y2="{nodes[-1]}" stroke="{t["border"]}" stroke-width="2"/>')
    body = lines + body
    height = y - 28 - 14 + pad if items[-1].get("children") else y - 28 - 6 + pad - 10
    style = (
        ".role{font-size:15px;font-weight:600}.org{font-size:13px;font-weight:600}.what{font-size:12.5px}"
        ".when{font-size:12.5px;font-weight:600}.where{font-size:12px}.crole{font-size:13.5px;font-weight:600}"
        ".cwhen{font-size:12px;font-weight:600}.pts{font-size:12px}"
    )
    return frame(height, theme, "".join(body), label, style)


def luminance(hex_color):
    r, g, b = (int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def icon(slug, x, y, size, theme):
    """Inline an icon's paths at (x, y), lifting near-black brand colours so they show on dark tiles."""
    src = (ICONS / f"{slug}.svg").read_text()
    outer = re.match(r"<svg[^>]*>", src).group(0)
    inner = re.sub(r"<title>.*?</title>", "", src[len(outer):].rsplit("</svg>", 1)[0])
    view = re.search(r'viewBox="([^"]+)"', outer).group(1)
    fill = re.search(r'fill="(#[0-9A-Fa-f]{6})"', outer)
    color = fill.group(1) if fill else FALLBACK_COLOR.get(slug, THEMES[theme]["text"])
    if theme == "dark" and luminance(color) < 0.3:
        color = THEMES["dark"]["text"]
    if theme == "light" and luminance(color) > 0.88:
        color = THEMES["light"]["text"]
    if theme == "dark":
        inner = inner.replace('fill="#252F3E"', f'fill="{THEMES["dark"]["text"]}"')
    inner = re.sub(r'id="([^"]+)"', rf'id="\1-{theme}"', inner)
    inner = re.sub(r'url\(#([^)]+)\)', rf'url(#\1-{theme})', inner)
    return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="{view}" fill="{color}">{inner}</svg>'


def app_icon(slug, x, y, size, theme):
    """A raster app icon that is already a tile, clipped to the same rounded square as the others."""
    data = base64.b64encode((ICONS / f"{slug}.png").read_bytes()).decode()
    clip = f"app-{theme}-{slug}"
    return (
        f'<clipPath id="{clip}"><rect x="{x}" y="{y}" width="{size}" height="{size}" rx="11"/></clipPath>'
        f'<image href="data:image/png;base64,{data}" x="{x}" y="{y}" width="{size}" height="{size}" clip-path="url(#{clip})"/>'
        f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="11" fill="none" stroke="{THEMES[theme]["border"]}"/>'
    )


def stack(theme):
    t = THEMES[theme]
    row, top, left, slot, tile = 84, 20, 168, 72, 44
    height = top * 2 + row * len(DATA["stack"]) - 14
    body = []
    for r, (group, items) in enumerate(DATA["stack"]):
        y = top + r * row
        body.append(f'<text x="24" y="{y + tile / 2 + 4}" class="label" fill="{t["muted"]}">{escape(group)}</text>')
        for i, (slug, name) in enumerate(items):
            x = left + i * slot + (slot - tile) / 2
            body.append(
                (
                    app_icon(slug, x, y, tile, theme)
                    if (ICONS / f"{slug}.png").exists()
                    else f'<rect x="{x}" y="{y}" width="{tile}" height="{tile}" rx="11" fill="{TILE[theme]}" stroke="{t["border"]}"/>'
                    + icon(slug, x + 11, y + 11, 22, theme)
                )
                + f'<text x="{x + tile / 2}" y="{y + tile + 16}" class="name" fill="{t["muted"]}" text-anchor="middle"'
                + (f' textLength="{slot - 6}" lengthAdjust="spacingAndGlyphs"' if len(name) * 6 > slot - 6 else "")
                + f'>{escape(name)}</text>'
            )
    style = ".label{font-size:12.5px;font-weight:600}.name{font-size:11px}"
    names = "; ".join(f"{g}: " + ", ".join(n for _, n in items) for g, items in DATA["stack"])
    return frame(height, theme, "".join(body), f"Tech stack. {names}", style)


def main():
    for theme in THEMES:
        (ASSETS / f"bg-experience-{theme}.svg").write_text(section(DATA["experience"], theme, "Experience"))
        (ASSETS / f"bg-education-{theme}.svg").write_text(section(DATA["education"], theme, "Education"))
        (ASSETS / f"bg-stack-{theme}.svg").write_text(stack(theme))
    print("wrote assets/bg-{experience,education,stack}-{light,dark}.svg")


if __name__ == "__main__":
    main()
