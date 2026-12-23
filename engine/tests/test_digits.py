"""What the proof doesn't yet count: the digit sums readers use, and the 22 Majors alone.

Each claim here is published (the proof's additions, the page), so each is a test over every case.
"""

from fractions import Fraction
from math import gcd

import pytest

from quint.cards import major
from quint.quint import (
    CONVENTIONS, Convention, counts, deck_cards, distribution, reduction_steps, spreads,
    traditional_quint,
)

DIGITS = [c for c in CONVENTIONS if c.reduction == "digits"]
MOD22 = [c for c in CONVENTIONS if c.reduction == "mod22"]
EVEN = [Fraction(0)] + [Fraction(1, 21)] * 21  # the even quint: I to XXI, never Le Mat


def unevenness(conv, k) -> Fraction:
    """Total variation from the even quint: the share of spreads whose quint would have to change
    for every numbered Major to come up 1 time in 21, and Le Mat never."""
    return sum(abs(p - e) for p, e in zip(distribution(conv, k), EVEN)) / 2


def never(conv, k) -> set[int]:
    return {i for i, c in enumerate(counts(conv, k)) if c == 0}


def test_three_majors_never_give_le_bateleur_or_la_papesse():
    # Le Mat 0: nor Le Mat, a total of 22 reducing to IIII.
    m0, m22 = Convention("majors", 0, "digits"), Convention("majors", 22, "digits")
    assert never(m0, 3) == never(m0, 4) == never(m0, 5) == {0, 1, 2}
    assert never(m22, 3) == never(m22, 4) == {1, 2}


def test_nor_three_of_78_with_courts_11_to_14_and_le_mat_22():
    assert never(Convention("full", 22, "digits", "11-14"), 3) == {1, 2}


def test_three_majors_cluster_mid_range():
    d0 = distribution(Convention("majors", 0, "digits"), 3)
    assert d0[5] == d0[6] == Fraction(1, 10)  # 2.1 times an even quint's 1 in 21
    assert max(d0) == Fraction(1, 10) and min(p for p in d0 if p) == d0[14]
    assert round(100 * float(d0[14]), 2) == 1.10
    d22 = distribution(Convention("majors", 22, "digits"), 3)
    assert max(d22) == d22[6] == Fraction(23, 220)


@pytest.mark.parametrize("mat,k,peak,rarest,rarest_pct", [
    (0, 4, 7, 16, 0.31), (0, 5, 9, 18, 0.07), (22, 4, 7, 17, 0.15), (22, 5, 9, 1, 0.004),
])
def test_four_and_five_majors_peak_at_7_to_11(mat, k, peak, rarest, rarest_pct):
    d = distribution(Convention("majors", mat, "digits"), k)
    assert max(d) == d[peak] and Fraction(1, 10) < d[peak] < Fraction(1, 9)
    top5 = sorted(range(22), key=lambda i: -d[i])[:5]
    assert set(top5) <= set(range(6, 13))
    assert min(p for p in d if p) == d[rarest]
    assert round(100 * float(d[rarest]), 3 if rarest_pct < 0.01 else 2) == rarest_pct


@pytest.mark.parametrize("mat,first", [(0, 2), (22, 7)])
def test_le_mat_never_comes_from_two_or_seven_majors_on(mat, first):
    conv = Convention("majors", mat, "digits")
    assert all(0 in never(conv, k) for k in range(first, 23))
    assert 0 not in never(conv, first - 1)
    # nor Le Soleil, Le Jugement or Le Monde from 8 or 9 on, until the spread is nearly the deck
    assert {19, 20, 21} <= never(conv, 9) and {19, 20, 21} <= never(conv, 12)


def test_twenty_two_is_iiii_with_le_mat_0():
    conv = Convention("majors", 0, "digits")
    assert reduction_steps(22, conv) == [22, 4]
    assert traditional_quint([major(0), major(1), major(21)], conv) == major(4)
    assert traditional_quint([major(0), major(1), major(21)], Convention("majors", 22, "digits")) == major(8)
    assert reduction_steps(22, Convention("majors", 22, "digits")) == [22]


@pytest.mark.parametrize("conv", DIGITS, ids=lambda c: c.key)
def test_digit_sums_never_even_out(conv):
    n = len(deck_cards(conv.deck))
    assert all(unevenness(conv, k) > Fraction(12, 100) for k in range(2, n))
    assert all(unevenness(conv, k) < Fraction(55, 100) for k in range(2, n))


@pytest.mark.parametrize("conv", [c for c in MOD22 if c.deck == "full"], ids=lambda c: c.key)
def test_mod22_over_78_is_within_five_percent_from_four_cards_but_never_even(conv):
    # Within 5% for 4 to 74 cards, but never within 4.4%: mod 22 gives Le Mat about 1 time in 22.
    assert all(unevenness(conv, k) < Fraction(5, 100) for k in range(4, 75))
    assert unevenness(conv, 3) > Fraction(5, 100) or conv.courts == "11-14"
    assert unevenness(conv, 2) > Fraction(5, 100)
    assert all(unevenness(conv, k) > Fraction(44, 1000) for k in range(1, 79))


@pytest.mark.parametrize("conv", [c for c in MOD22 if c.deck == "majors"], ids=lambda c: c.key)
def test_mod22_over_the_majors_is_exact_when_k_is_prime_to_22(conv):
    # Shifting every card of a k-card spread up by one (mod 22) shifts its sum by k. When k is
    # prime to 22 the 22 shifts of a spread are distinct and give every residue once.
    for k in range(1, 22):
        exact = len(set(counts(conv, k))) == 1
        assert exact == (gcd(k, 22) == 1)
    assert counts(conv, 22)[231 % 22] == 1 and major(11).label == "XI LA·FORCE"


# The proof's additions (proof_additions.md), Theorems 4 and 5 as stated there.


def test_theorem_4_as_stated():
    for k in range(3, 6):
        assert {1, 2} <= never(Convention("majors", 0, "digits"), k)
    for k in range(2, 5):
        assert {1, 2} <= never(Convention("majors", 22, "digits"), k)
    assert never(Convention("majors", 22, "digits"), 5) == {2}
    assert not {1, 2} & never(Convention("majors", 0, "digits"), 6)
    assert {1, 2} <= never(Convention("full", 22, "digits", "11-14"), 3)
    for mat in (0, 22):
        assert not {1, 2} & never(Convention("full", mat, "digits", "zero"), 3)


@pytest.mark.parametrize("mat,shift", [(0, 0), (22, 1)])
def test_theorem_5_as_stated(mat, shift):
    conv = Convention("majors", mat, "digits")
    for k in range(1, 23):
        nv = never(conv, k)
        assert (0 in nv) == (k >= (2 if mat == 0 else 7))
        assert (21 in nv) == (k >= 8 - shift)
        assert (20 in nv) == (k >= 7 - shift)
        if 7 - shift <= k <= 13 - shift:
            assert 19 in nv
    # the range is tight: Le Soleil can come up just either side of it
    assert 19 not in never(conv, 6 - shift) and 19 not in never(conv, 14 - shift)
    assert {0, 19, 20, 21} <= never(conv, 10)
