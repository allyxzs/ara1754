"""Gymnastics routine core: D score from the eight counting elements
plus connection bonus, E score from 10 minus deductions, total and grade.
Simplified scoring model, deterministic, stdlib only."""
import json

APPARATUS = {1: "vault", 2: "bars", 3: "beam", 4: "floor"}
ELEMENTS = [("mount", 0.3), ("acro_line", 0.6), ("dance", 0.4),
            ("turn", 0.3), ("leap", 0.4), ("dismount", 0.5)]
COUNTING_MAX = 8


def _clamp(v, lo, hi):
    return min(hi, max(lo, v))


def build(inp):
    elements = int(round(_clamp(float(inp.get("elements", 9)), 0, 20)))
    avg = _clamp(float(inp.get("avg_value", 0.5)), 0, 1.0)
    connection = _clamp(float(inp.get("connection", 0.3)), 0, 2.0)
    deductions = _clamp(float(inp.get("deductions", 1.2)), 0, 10.0)
    apparatus = int(round(_clamp(float(inp.get("apparatus", 3)), 1, 4)))
    counting = min(elements, COUNTING_MAX)
    d_score = counting * avg + connection
    e_score = _clamp(10.0 - deductions, 0.0, 10.0)
    total = d_score + e_score
    grade = ("elite" if total >= 14 else "strong" if total >= 12.5
             else "developing" if total >= 11 else "foundation")
    # Element values scaled around the routine average, deterministic.
    values = [round(avg * (0.6 + base), 2) for _, base in ELEMENTS]
    items = [{"k": k, "detail": f"{v:.2f}"} for (k, _), v in zip(ELEMENTS, values)]
    return {
        "elements": elements, "counting": counting,
        "dropped": elements - counting, "d_score": d_score,
        "e_score": e_score, "total": total, "connection": connection,
        "deductions": deductions, "apparatus": apparatus,
        "grade": grade, "values": values, "items": items,
    }


def demo_input():
    return {"elements": 9, "avg_value": 0.5, "connection": 0.3,
            "deductions": 1.2, "apparatus": 3}


def parse_input(text):
    data = demo_input()
    try:
        data.update(json.loads(text))
    except (ValueError, TypeError):
        pass
    return data


def report_json(r):
    return json.dumps({
        "metrics": [
            {"k": "total", "v": f"{r['total']:.2f}"},
            {"k": "d_score", "v": f"{r['d_score']:.2f}"},
            {"k": "e_score", "v": f"{r['e_score']:.2f}"},
            {"k": "counting", "v": f"{r['counting']}/{r['elements']}"},
        ],
        "rows": [
            {"k": "apparatus", "v": f"@app_{r['apparatus']}"},
            {"k": "dropped", "v": str(r["dropped"])},
            {"k": "connection", "v": f"{r['connection']:.2f}"},
            {"k": "deductions", "v": f"{r['deductions']:.2f}"},
            {"k": "grade", "v": f"@rec_{r['grade']}"},
        ],
        "hero": {"values": r["values"]},
        "items": r["items"],
    })


def demo_json():
    return report_json(build(demo_input()))


def print_report(r):
    for it in r["items"]:
        print(f"{it['k']:<10} value {it['detail']}")
    print(f"D {r['d_score']:.2f} + E {r['e_score']:.2f} = {r['total']:.2f} "
          f"| counting {r['counting']}/{r['elements']} elements")
    print(f"apparatus {APPARATUS[r['apparatus']]} | connection {r['connection']:.2f} "
          f"| deductions {r['deductions']:.2f} | grade: {r['grade']}")
