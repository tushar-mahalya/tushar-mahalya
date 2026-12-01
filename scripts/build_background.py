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


def section(items, theme, label):
    """Resume-style rows: logo, role, organisation and summary on the left; dates and place on the right.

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
            f'<text x="{text_x}" y="{y + 50}" class="what" fill="{t["muted"]}">{escape(it["what"])}</text>'
            f'<text x="{right_x}" y="{y + 12}" class="when" fill="{t["text"]}" text-anchor="end">{escape(it["when"])}</text>'
            f'<text x="{right_x}" y="{y + 31}" class="where" fill="{t["muted"]}" text-anchor="end">{escape(it.get("where", ""))}</text>'
        )
        y += 70
        children = it.get("children", [])
        if children:
            row, inset = 54, 12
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
                    logo_node(ch["logo"], text_x + 12, cy + 16, 26, ring, theme, f"c-{theme}-{label[:3]}-{i}-{j}")
                    + f'<text x="{text_x + 40}" y="{cy + 14}" class="crole" fill="{t["text"]}">{escape(ch["role"])}</text>'
                    f'<text x="{text_x + 40}" y="{cy + 33}" class="what" fill="{t["muted"]}">{escape(ch["what"])}</text>'
                    f'<text x="{right_x - 14}" y="{cy + 14}" class="cwhen" fill="{t["text"]}" text-anchor="end">{escape(ch["when"])}</text>'
                    f'<text x="{right_x - 14}" y="{cy + 33}" class="where" fill="{t["muted"]}" text-anchor="end">{escape(ch.get("where", ""))}</text>'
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
        ".cwhen{font-size:12px;font-weight:600}"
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
