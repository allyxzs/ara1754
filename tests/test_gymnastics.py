import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from gymnastics_routine.core import build, demo_input, parse_input
from gymnastics_routine.grafico import grafico_svg
from gymnastics_routine.server import handle, health_json
from gymnastics_routine.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestRoutine(unittest.TestCase):
    def test_demo_math(self):
        r = build(demo_input())
        self.assertEqual(r["counting"], 8)
        self.assertEqual(r["dropped"], 1)
        self.assertAlmostEqual(r["d_score"], 4.3)
        self.assertAlmostEqual(r["e_score"], 8.8)
        self.assertAlmostEqual(r["total"], 13.1)
        self.assertEqual(r["grade"], "strong")
        self.assertEqual(len(r["items"]), 6)

    def test_grades_and_clamps(self):
        elite = build({"elements": 8, "avg_value": 0.7, "connection": 0.4,
                        "deductions": 0.6, "apparatus": 4})
        self.assertEqual(elite["grade"], "elite")
        base = build({"elements": 5, "avg_value": 0.2, "connection": 0,
                       "deductions": 3.0, "apparatus": 1})
        self.assertEqual(base["grade"], "foundation")
        clamped = build({"elements": 99, "avg_value": 5, "connection": 9,
                          "deductions": 99, "apparatus": 9})
        self.assertEqual(clamped["counting"], 8)
        self.assertEqual(clamped["e_score"], 0.0)
        self.assertEqual(clamped["apparatus"], 4)

    def test_parse_and_grafico(self):
        inp = parse_input('{"elements":9,"avg_value":0.5,"connection":0.3,'
                          '"deductions":1.2,"apparatus":3}')
        self.assertAlmostEqual(build(inp)["total"], 13.1)
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("#a78bfa", grafico_svg())

    def test_health_and_routes(self):
        self.assertEqual(health_json(),
                         '{"ok":true,"agente":"ara1754","porta":17540}')
        self.assertEqual(handle("GET", "/")[0], 200)
        code, _, body = handle("GET", "/api/demo")
        self.assertEqual(code, 200)
        self.assertIn("items", json.loads(body))
        self.assertEqual(handle("POST", "/api/build",
                                '{"elements": 9, "avg_value": 0.5, "connection": 0.3, "deductions": 1.2, "apparatus": 3}')[0], 200)
        self.assertEqual(handle("GET", "/nope")[0], 404)

    def test_trilingual(self):
        seg = PAGE[PAGE.index("const I18N = "):]
        keysets = {}
        for lang in ("en", "pt", "es"):
            rest = seg[seg.index(f'"{lang}":'):]
            ends = [i for i in (rest.find("},"), rest.find("};")) if i >= 0]
            part = rest[:min(ends)]
            toks = part.split('"')
            keys = {toks[i] for i in range(len(toks) - 1)
                     if toks[i + 1].startswith(":")}
            keys.discard(lang)
            keysets[lang] = keys
        self.assertGreaterEqual(len(keysets["en"]), 30)
        self.assertEqual(keysets["en"], keysets["pt"])
        self.assertEqual(keysets["en"], keysets["es"])
        for needle in ('data-lang="en"', 'data-lang="pt"',
                       'data-lang="es"', "localStorage"):
            self.assertIn(needle, PAGE)
        for fname in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, fname), encoding="utf-8") as fh:
                txt = fh.read()
            self.assertIn("README.pt-BR.md", txt)
            self.assertIn("README.es.md", txt)


if __name__ == "__main__":
    unittest.main()
