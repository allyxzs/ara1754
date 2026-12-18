"""Deterministic apparatus-silhouettes chart of the demo routine."""
from .core import build, demo_input


def grafico_svg():
    r = build(demo_input())
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 450">'
         '<rect width="760" height="450" rx="24" fill="#120a24"/>'
         '<text x="36" y="52" font-family="sans-serif" font-size="26" '
         'font-weight="700" fill="#f5f3ff">ARA 1754 — Apparatus silhouettes</text>']
    s.append(f'<text x="36" y="84" font-family="sans-serif" font-size="16" '
             f'fill="#c4b5e8">D {r["d_score"]:.2f} + E {r["e_score"]:.2f} '
             f'= {r["total"]:.2f} · counting {r["counting"]}/{r["elements"]}</text>')
    s.append('<line x1="150" y1="110" x2="150" y2="170" stroke="#c4b5e8" stroke-width="4"/>'
             '<line x1="250" y1="110" x2="250" y2="170" stroke="#c4b5e8" stroke-width="4"/>'
             '<circle cx="150" cy="190" r="20" fill="none" stroke="#a78bfa" stroke-width="7"/>'
             '<circle cx="250" cy="190" r="20" fill="none" stroke="#f5f3ff" stroke-width="7" opacity="0.8"/>'
             '<rect x="400" y="200" width="220" height="10" rx="5" fill="#a78bfa"/>'
             '<path d="M440 210 L420 320 M580 210 L600 320" stroke="#c4b5e8" stroke-width="6"/>'
             '<rect x="80" y="372" width="600" height="12" rx="6" fill="#a78bfa" opacity="0.55"/>')
    for i, (it, v) in enumerate(zip(r["items"], r["values"])):
        x = 125 + i * 102
        rad = 16 + v * 26
        s.append(f'<circle cx="{x}" cy="322" r="{rad:.0f}" fill="#a78bfa" '
                 f'opacity="{0.35 + 0.09 * i:.2f}"/>'
                 f'<text x="{x}" y="327" font-family="sans-serif" font-size="14" '
                 f'font-weight="800" fill="#f5f3ff" text-anchor="middle">{v:.2f}</text>'
                 f'<text x="{x}" y="412" font-family="sans-serif" font-size="12" '
                 f'fill="#c4b5e8" text-anchor="middle">{it["k"]}</text>')
    s.append("</svg>\n")
    return "".join(s)
