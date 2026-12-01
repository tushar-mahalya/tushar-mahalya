"""Render the Ledger RAG and Jan Setu banners into assets/. Usage: python3 scripts/build_banners.py assets

Reads the Jan Setu logo from ~/Projects/Jan-Setu; edit the banner() calls below to change the copy.
"""
import re, sys
out = sys.argv[1]
font = "font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

def chips(items, y, fg, bg, border, x=88):
    parts = []
    for t in items:
        w = int(34 + len(t) * 12.6)
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="58" rx="29" fill="{bg}" stroke="{border}" stroke-width="2"/>'
                     f'<text x="{x + w / 2}" y="{y + 38}" text-anchor="middle" font-size="24" font-weight="600" fill="{fg}">{t}</text>')
        x += w + 16
    return "".join(parts)

def banner(bg, border, logo, title, title_fg, head, head_fg, sub, sub_fg, chip_items, chip_colors, stack, stack_fg):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="630" viewBox="0 0 1200 630">'
            f'<style>text{{{font}}}</style><rect width="1200" height="630" fill="{bg}"/>'
            f'<rect x="1" y="1" width="1198" height="628" fill="none" stroke="{border}" stroke-width="2"/>'
            f'{logo}<text x="232" y="168" font-size="80" font-weight="700" fill="{title_fg}">{title}</text>'
            f'<text x="88" y="318" font-size="50" font-weight="700" fill="{head_fg}">{head}</text>'
            f'<text x="88" y="374" font-size="31" fill="{sub_fg}">{sub}</text>'
            f'{chips(chip_items, 436, *chip_colors)}'
            f'<text x="88" y="566" font-size="25" fill="{stack_fg}">{stack}</text></svg>\n')

ledger_logo = ('<svg x="88" y="88" width="120" height="120" viewBox="0 0 40 40"><rect width="40" height="40" rx="12" fill="#1d6555"/>'
               '<path d="M12 11v18h17M18 11v12h11M24 11v6h5" fill="none" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/></svg>')
open(f"{out}/build-ledger-rag.svg", "w").write(banner(
    "#0c2a24", "#1f5a4d", ledger_logo, "Ledger RAG", "#ffffff",
    "Answers that cite their evidence", "#e6f2ee",
    "RAG over financial disclosures. Uncited answers abstain.", "#9cc7bb",
    ["Hybrid retrieval in Qdrant", "Server-side tenant ACLs", "Chat + voice"], ("#c9eee2", "#123a32", "#2b6b5c"),
    "FastAPI · LangGraph · Qdrant · OIDC · OpenTelemetry · Modal", "#79ad9e"))

logo = open("/Users/tusharsharma/Projects/Jan-Setu/jan-setu-logo.svg").read()
logo = re.sub(r"<\?xml[^>]*\?>", "", logo)
logo = re.sub(r'<svg ([^>]*?)width="1152" height="928"', r'<svg \1x="72" y="80" width="150" height="121"', logo, count=1)
open(f"{out}/build-jan-setu.svg", "w").write(banner(
    "#f6f4ee", "#d9d4c7", logo, "Jan Setu", "#0c4f50",
    "A people's bridge for civic complaints", "#1d2b2b",
    "Voice note or web form in, routed grievance out.", "#5b6b6a",
    ["Multilingual speech-to-text", "Photo verification", "LLM failover"], ("#0c6263", "#e3efec", "#a9cfc8"),
    "FastAPI · PostgreSQL · React · WhatsApp Cloud API · Sarvam AI", "#7a8786"))
