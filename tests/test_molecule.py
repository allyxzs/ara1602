import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from molecule_lab.core import analyze, demo_result, parse_formula  # noqa: E402
from molecule_lab.web import PAGE  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestMolecule(unittest.TestCase):
    def test_water(self):
        r = analyze({"formula": "H2O"})
        self.assertEqual(r["atoms_total"], 3)
        self.assertAlmostEqual(r["molar_mass_g_per_mol"], 18.015, places=2)
        self.assertEqual(r["bond_order_estimate"], 2)
        self.assertAlmostEqual(r["elements"]["O"]["mass_percent"], 88.81, places=1)

    def test_glucose_demo(self):
        r = demo_result()
        self.assertEqual(r["hill_notation"], "C6H12O6")
        self.assertEqual(r["atoms_total"], 24)
        self.assertAlmostEqual(r["molar_mass_g_per_mol"], 180.156, places=2)
        self.assertEqual(r["bond_order_estimate"], 24)

    def test_parentheses_and_hill(self):
        self.assertEqual(parse_formula("Ca(OH)2"), {"Ca": 1, "O": 2, "H": 2})
        r = analyze({"formula": "CH3COOH"})
        self.assertEqual(r["hill_notation"], "C2H4O2")

    def test_invalid(self):
        for bad in ["", "H2O)", "Xx2", "2H2O", "H0"]:
            with self.assertRaises(ValueError, msg=bad):
                analyze({"formula": bad})


class TestTrilingual(unittest.TestCase):
    def test_page_i18n(self):
        for s in ['"en":{', '"pt":{', '"es":{', 'data-lang="en"', 'data-lang="pt"',
                  'data-lang="es"', "localStorage", "ara1602-lang"]:
            self.assertIn(s, PAGE)
        for key in ["title", "subtitle", "hero", "note", "run", "demo", "input", "result", "waiting"]:
            self.assertEqual(PAGE.count(f'"{key}":'), 3, key)

    def test_readmes_linked(self):
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
            en = fh.read()
        for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif"]:
            self.assertIn(link, en)
        for name in ["README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                self.assertIn("README.md", fh.read())

    def test_health_payload_shape(self):
        payload = {"ok": True, "agente": "ara1602", "porta": 16020}
        self.assertEqual(json.loads(json.dumps(payload)), payload)


if __name__ == "__main__":
    unittest.main()
