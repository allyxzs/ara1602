"""ARA 1602 Molecule Builder Lab core.

Parses a chemical formula (with parentheses), counts atoms, computes molar
mass and mass composition, Hill notation, and a simple bond-order estimate
(sum of typical valences / 2) that is exact for many small molecules and
labelled as an estimate.
"""
import re

# symbol: (molar mass g/mol, typical valence)
ELEMENTS = {
    "H": (1.008, 1), "He": (4.003, 0), "Li": (6.94, 1), "Be": (9.012, 2),
    "B": (10.81, 3), "C": (12.011, 4), "N": (14.007, 3), "O": (15.999, 2),
    "F": (18.998, 1), "Ne": (20.180, 0), "Na": (22.990, 1), "Mg": (24.305, 2),
    "Al": (26.982, 3), "Si": (28.085, 4), "P": (30.974, 3), "S": (32.06, 2),
    "Cl": (35.45, 1), "Ar": (39.948, 0), "K": (39.098, 1), "Ca": (40.078, 2),
    "Fe": (55.845, 2), "Cu": (63.546, 2), "Zn": (65.38, 2), "Br": (79.904, 1),
    "Ag": (107.868, 1), "I": (126.904, 1), "Ba": (137.327, 2), "Au": (196.967, 1),
    "Hg": (200.592, 2), "Pb": (207.2, 2),
}
TOKEN = re.compile(r"([A-Z][a-z]?|\(|\)|\d+)")


def parse_formula(formula):
    tokens = TOKEN.findall(formula)
    if "".join(tokens) != formula or not tokens:
        raise ValueError(f"invalid formula: {formula!r}")
    pos = 0

    def parse(stop=False):
        nonlocal pos
        counts = {}
        while pos < len(tokens):
            tok = tokens[pos]
            if tok == ")":
                if not stop:
                    raise ValueError("unbalanced parenthesis")
                pos += 1
                return counts
            if tok == "(":
                pos += 1
                inner = parse(stop=True)
                mult = read_num()
                for el, k in inner.items():
                    counts[el] = counts.get(el, 0) + k * mult
            elif tok[0].isalpha():
                if tok not in ELEMENTS:
                    raise ValueError(f"unknown element: {tok}")
                pos += 1
                counts[tok] = counts.get(tok, 0) + read_num()
            else:
                raise ValueError(f"unexpected token: {tok}")
        if stop:
            raise ValueError("unclosed parenthesis")
        return counts

    def read_num():
        nonlocal pos
        if pos < len(tokens) and tokens[pos].isdigit():
            n = int(tokens[pos]); pos += 1
            if n == 0:
                raise ValueError("zero subscript makes no sense")
            return n
        return 1

    counts = parse()
    if not counts:
        raise ValueError("empty formula")
    return counts


def hill(counts):
    if "C" in counts:
        order = ["C"] + (["H"] if "H" in counts else []) + sorted(
            e for e in counts if e not in ("C", "H"))
    else:
        order = sorted(counts)
    return "".join(e + (str(counts[e]) if counts[e] > 1 else "") for e in order)


def analyze(inp):
    formula = str(inp.get("formula", "")).strip()
    counts = parse_formula(formula)
    mass = sum(ELEMENTS[e][0] * k for e, k in counts.items())
    composition = {
        e: {"atoms": k, "mass_g_per_mol": round(ELEMENTS[e][0] * k, 3),
            "mass_percent": round(100 * ELEMENTS[e][0] * k / mass, 2)}
        for e, k in sorted(counts.items())
    }
    valence_sum = sum(ELEMENTS[e][1] * k for e, k in counts.items())
    return {
        "reference_date": "2026-12-18",
        "formula": formula,
        "hill_notation": hill(counts),
        "atoms_total": sum(counts.values()),
        "elements": composition,
        "molar_mass_g_per_mol": round(mass, 3),
        "bond_order_estimate": valence_sum / 2,
        "note": "Bond estimate = sum of typical valences / 2 (double bonds count twice). "
                "Exact for H2O, CO2, CH4, C6H12O6; only an estimate for ions, metals and unusual valences.",
    }


def demo_result():
    return analyze({"formula": "C6H12O6"})
