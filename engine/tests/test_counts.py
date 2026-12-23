"""The conventions, and the exact counts checked against brute-force enumeration of every spread."""

import itertools
from math import comb

import pytest

from quint.cards import DECK, major, minor, parse_card
from quint.quint import (
    CONVENTIONS, Convention, card_of, counts, deck_cards, distribution, odds, reduction_steps,
    spreads, traditional_quint, value,
)

MAJORS = [c for c in CONVENTIONS if c.deck == "majors"]
FULL = [c for c in CONVENTIONS if c.deck == "full"]


def test_twelve_conventions_with_distinct_keys():
    assert len(MAJORS) == 4 and len(FULL) == 8
    assert len({c.key for c in CONVENTIONS}) == 12
    assert Convention("full", 22, "digits", "11-14").key == "full/courts11-14/mat22/digits"
    assert Convention("majors", 0, "mod22").key == "majors/mat0/mod22"


@pytest.mark.parametrize("bad", [
    dict(deck="majors", mat=0, reduction="digits", courts="zero"),
    dict(deck="full", mat=0, reduction="digits"),
    dict(deck="full", mat=1, reduction="digits", courts="zero"),
    dict(deck="full", mat=0, reduction="mod21", courts="zero"),
    dict(deck="full", mat=0, reduction="digits", courts="11"),
    dict(deck="tarot", mat=0, reduction="digits"),
])
def test_bad_conventions_are_errors(bad):
    with pytest.raises(ValueError):
        Convention(**bad)


def test_values():
    c0 = Convention("full", 0, "digits", "zero")
    c22 = Convention("full", 22, "digits", "11-14")
    assert value(major(0), c0) == 0 and value(major(0), c22) == 22
    assert value(major(21), c0) == 21
    assert value(parse_card("As de Coupes"), c0) == 1 and value(parse_card("Dix d'Épées"), c22) == 10
    assert [value(minor(r), c0) for r in range(10, 14)] == [0, 0, 0, 0]
    assert [value(minor(r), c22) for r in range(10, 14)] == [11, 12, 13, 14]
    with pytest.raises(ValueError):
        value(minor(0), Convention("majors", 0, "digits"))


def test_value_multiplicities_are_the_proofs_section_1_1():
    zero = [value(c, Convention("full", 0, "mod22", "zero")) for c in DECK]
    assert zero.count(0) == 17
    assert all(zero.count(v) == 5 for v in range(1, 11))
    assert all(zero.count(v) == 1 for v in range(11, 22))
    courts = [value(c, Convention("full", 0, "mod22", "11-14")) for c in DECK]
    assert all(courts.count(v) == 5 for v in range(1, 15))
    assert all(courts.count(v) == 1 for v in (0, *range(15, 22)))


def test_reductions():
    digits = Convention("majors", 22, "digits")
    assert reduction_steps(19, digits) == [19]
    assert reduction_steps(22, digits) == [22]
    assert reduction_steps(23, digits) == [23, 5]
    assert reduction_steps(48, digits) == [48, 12]
    assert reduction_steps(199, digits) == [199, 19]
    assert reduction_steps(399, Convention("full", 22, "digits", "zero")) == [399, 21]
    assert reduction_steps(499, Convention("full", 22, "digits", "zero")) == [499, 22]
    assert reduction_steps(599, Convention("full", 22, "digits", "zero")) == [599, 23, 5]
    assert reduction_steps(48, Convention("majors", 22, "mod22")) == [48, 4]
    assert card_of(22) == card_of(0) == major(0)


def test_traditional_quint_examples():
    # La Lune + Le Soleil + Le Pape = 18 + 19 + 5 = 42 -> 6 (L'Amoureux) by digits, 20 by mod 22.
    spread = [parse_card(n) for n in ("La Lune", "Le Soleil", "Le Pape")]
    assert traditional_quint(spread, Convention("majors", 22, "digits")) == major(6)
    assert traditional_quint(spread, Convention("majors", 22, "mod22")) == major(20)
    # Le Mat + Le Monde: 21 by both with Le Mat 0; 43 -> 7 by digits with Le Mat 22.
    pair = [major(0), major(21)]
    assert traditional_quint(pair, Convention("majors", 0, "digits")) == major(21)
    assert traditional_quint(pair, Convention("majors", 22, "digits")) == major(7)
    with pytest.raises(ValueError):
        traditional_quint([major(3), major(3)], Convention("majors", 0, "digits"))
    with pytest.raises(ValueError):
        traditional_quint([minor(3)], Convention("majors", 0, "digits"))
    with pytest.raises(ValueError):
        traditional_quint([], Convention("majors", 0, "digits"))


def brute_counts(conv, k):
    out = [0] * 22
    for spread in itertools.combinations(deck_cards(conv.deck), k):
        out[traditional_quint(spread, conv).index] += 1
    return out


@pytest.mark.parametrize("conv", MAJORS, ids=lambda c: c.key)
@pytest.mark.parametrize("k", [1, 2, 3, 4, 5, 6, 17, 18, 19, 20, 21, 22])
def test_majors_counts_match_enumeration(conv, k):
    assert counts(conv, k) == brute_counts(conv, k)


@pytest.mark.parametrize("conv", FULL, ids=lambda c: c.key)
@pytest.mark.parametrize("k", [1, 2, 3, 76, 77, 78])
def test_full_deck_counts_match_enumeration(conv, k):
    if k < 70:
        assert counts(conv, k) == brute_counts(conv, k)
    else:  # a spread of 76-78 is the deck less 0-2 cards: enumerate what is left out
        out = [0] * 22
        for left_out in itertools.combinations(DECK, 78 - k):
            spread = [c for c in DECK if c not in left_out]
            out[traditional_quint(spread, conv).index] += 1
        assert counts(conv, k) == out


@pytest.mark.parametrize("conv", CONVENTIONS, ids=lambda c: c.key)
def test_counts_add_up_at_every_size(conv):
    n = len(deck_cards(conv.deck))
    for k in range(1, n + 1):
        assert sum(counts(conv, k)) == comb(n, k) == spreads(conv.deck, k)
        assert sum(distribution(conv, k)) == 1


def test_odds():
    conv = Convention("majors", 22, "digits")
    assert odds(major(1), conv, 3) == 0
    assert odds(major(5), conv, 1) * 22 == 1
