"""The proof (``Tarot_quint_distribution_proof.md``), section by section, over every case."""

import itertools
from fractions import Fraction
from math import perm

import pytest

from quint.cards import DECK, major
from quint.quint import (
    CONVENTIONS, Convention, counts, distribution, lehmer_counts, lehmer_quint, lehmer_ranks,
    ordered_spreads, rejection_quint, spreads,
)

MOD22_FULL = [c for c in CONVENTIONS if c.deck == "full" and c.reduction == "mod22"]
EVEN = Fraction(1, 22)


def pct(f: Fraction) -> float:
    return round(100 * float(f), 2)


# §1.1 Face-value multiplicity skew


def test_one_card_ratios():
    zero = distribution(Convention("full", 0, "mod22", "zero"), 1)
    assert max(zero) / min(zero) == 17
    assert (pct(max(zero)), pct(min(zero))) == (21.79, 1.28)
    courts = distribution(Convention("full", 0, "mod22", "11-14"), 1)
    assert max(courts) / min(courts) == 5
    assert (pct(max(courts)), pct(min(courts))) == (6.41, 1.28)


# §1.2 Theorem 1 and Corollary 1.1


def total_mod22(conv):
    from quint.quint import value
    return sum(value(c, conv) for c in DECK) % 22


@pytest.mark.parametrize("conv", MOD22_FULL, ids=lambda c: c.key)
def test_theorem_1_spread_size_symmetry(conv):
    v = total_mod22(conv)
    for k in range(1, 78):
        p, q = distribution(conv, k), distribution(conv, 78 - k)
        assert all(p[x] == q[(v - x) % 22] for x in range(22))


@pytest.mark.parametrize("conv", MOD22_FULL, ids=lambda c: c.key)
def test_corollary_1_1_full_deck_collapse(conv):
    c = counts(conv, 78)
    assert c[total_mod22(conv)] == 1 and sum(c) == 1


# §2 The Lehmer-rank quint: 1 in 21 over the numbered Majors, Le Mat never

EVEN_COUNT = lambda deck, k: [0] + [ordered_spreads(deck, k) // 21] * 21


def test_21_divides_every_ordered_spread_count():
    assert 78 * 77 == 6006 == 21 * 286
    assert all(perm(78, k) % 21 == 0 for k in range(2, 79))
    assert all(perm(22, k) % 21 == 0 for k in range(2, 23))
    assert perm(78, 1) % 21 and perm(22, 1) % 21


@pytest.mark.parametrize("deck,k", [("full", 1), ("full", 2), ("full", 3),
                                    ("majors", 1), ("majors", 2), ("majors", 3), ("majors", 4)])
def test_lemma_1_ranks_are_a_bijection_onto_the_product(deck, k):
    cards = DECK if deck == "full" else DECK[:22]
    n = len(cards)
    seen = set()
    for spread in itertools.permutations(cards, k):
        ranks = tuple(lehmer_ranks(spread, deck))
        assert all(0 <= r <= n - 1 - i for i, r in enumerate(ranks))
        seen.add(ranks)
    assert len(seen) == perm(n, k)  # injective onto a set the size of the product: bijective


def test_first_and_second_ranks_mod_21():
    # 7 r_1 mod 21 is 0, 7 or 14, each for 26 of the 78 values of r_1 ...
    first = [0] * 21
    for r in range(78):
        first[7 * r % 21] += 1
    assert [first[0], first[7], first[14]] == [26] * 3 and sum(first) == 78
    # ... and r_2 mod 21 is 4/77 on 0-13, 3/77 on 14-20 ...
    second = [0] * 21
    for r in range(77):
        second[r % 21] += 1
    assert second == [4] * 14 + [3] * 7
    # ... so x, x - 7 and x - 14, one in each third of Z_21, always take 4 + 4 + 3.
    for x in range(21):
        assert sorted(second[(x - 7 * j) % 21] for j in range(3)) == [3, 4, 4]


@pytest.mark.parametrize("deck,k", [("full", 2), ("full", 3),
                                    ("majors", 2), ("majors", 3), ("majors", 4)])
def test_theorem_2_by_enumeration(deck, k):
    cards = DECK if deck == "full" else DECK[:22]
    out = [0] * 22
    for spread in itertools.permutations(cards, k):
        out[lehmer_quint(spread, deck).index] += 1
    assert out == lehmer_counts(deck, k) == EVEN_COUNT(deck, k)


def test_theorem_2_at_every_size():
    for k in range(2, 79):
        assert lehmer_counts("full", k) == EVEN_COUNT("full", k)
    # Over the 22 Majors alone (Theorem 6) the same weight serves: r_2 is already even mod 21.
    for k in range(2, 23):
        assert lehmer_counts("majors", k) == EVEN_COUNT("majors", k)


@pytest.mark.parametrize("k", [2, 3])
def test_a_spread_of_majors_has_the_same_quint_from_22_or_78(k):
    # One weight for both, and the Majors first in the canonical order (proof additions, §5).
    for spread in itertools.permutations(DECK[:22], k):
        assert lehmer_ranks(spread, "majors") == lehmer_ranks(spread, "full")
        assert lehmer_quint(spread, "majors") == lehmer_quint(spread, "full")


def test_le_mat_is_never_the_quint_but_counts_in_the_ranks():
    # Le Mat drawn first is rank 0; the same spread with Le Monde first ranks differently.
    a = [major(0), major(5), major(9)]
    b = [major(21), major(5), major(9)]
    assert lehmer_ranks(a, "majors") == [0, 4, 7] and lehmer_ranks(b, "majors") == [21, 5, 8]
    assert lehmer_quint(a, "majors") == major((0 + 4 + 7) % 21 + 1)
    assert lehmer_quint(b, "majors") == major((7 * 21 + 5 + 8) % 21 + 1)


def test_theorem_2_needs_the_weight_of_7():
    # Unweighted, two cards from 78 are not even: the weight 7 is what evens them.
    out = [0] * 21
    for r1 in range(78):
        for r2 in range(77):
            out[(r1 + r2) % 21] += 1
    assert len(set(out)) > 1
    c = lehmer_counts("full", 1)
    assert c[0] == 0 and c[1] == c[8] == c[15] == 26 and sum(c) == 78
    for deck in ("full", "majors"):
        with pytest.raises(ValueError):
            lehmer_quint([major(5)], deck)


# §3 The single-card exception


def test_theorem_3_no_even_quint_from_one_card():
    assert 78 % 21 and 156 % 21 and 22 % 21 and 44 % 21
    assert 78 % 7 and 156 % 7


@pytest.mark.parametrize("deck,redraws", [("full", 15), ("majors", 1)])
def test_rejection_sampling_is_exactly_even(deck, redraws):
    cards = DECK if deck == "full" else DECK[:22]
    out = [0] * 22
    redrawn = 0
    for card in cards:
        q = rejection_quint(card, deck)
        if q is None:
            redrawn += 1
        else:
            out[q.index] += 1
    assert out[0] == 0 and len(set(out[1:])) == 1 and redrawn == redraws
