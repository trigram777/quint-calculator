"""The figures printed in proof_additions.md, checked against the engine's exact counts."""

import re
from fractions import Fraction
from pathlib import Path

from quint.quint import Convention, distribution

ADDITIONS = Path(__file__).resolve().parents[2] / "proof_additions.md"
COLUMNS = [Convention("majors", 0, "digits"), Convention("majors", 22, "digits"),
           Convention("full", 0, "digits", "zero"),
           Convention("full", 22, "digits", "11-14"), Convention("full", 0, "mod22", "zero")]
EVEN = [Fraction(0)] + [Fraction(1, 21)] * 21  # the even quint: I to XXI, never Le Mat


def printed(u: Fraction) -> str:
    """As the table prints it: 0% only when exact, else one decimal."""
    return "0%" if u == 0 else f"{100 * float(u):.1f}%"


def test_unevenness_table():
    rows = [line for line in ADDITIONS.read_text().splitlines()
            if re.match(r"\| \d+ \|", line)]
    assert len(rows) == 12
    for line in rows:
        cells = [c.strip() for c in line.strip("|").split("|")]
        k = int(cells[0])
        for conv, cell in zip(COLUMNS, cells[1:]):
            if cell == "":
                assert conv.deck == "majors" and k > 22
                continue
            u = sum(abs(p - e) for p, e in zip(distribution(conv, k), EVEN)) / 2
            assert cell == printed(u), (k, conv.key, cell, printed(u))


def test_three_card_figures():
    d = distribution(Convention("majors", 0, "digits"), 3)
    assert d[5] == d[6] == Fraction(1, 10) and d[14] == Fraction(17, 1540)
    rare = {(mat, k): min(p for p in distribution(Convention("majors", mat, "digits"), k) if p)
            for mat in (0, 22) for k in (4, 5)}
    assert [f"{100 * float(rare[key]):.2g}" for key in sorted(rare)] == ["0.31", "0.068", "0.15", "0.0038"]
