"""The quint of a spread, the traditional way and the even way, and its exact odds.

The traditional quint adds the values of a spread's cards and reduces the total to one of the 22
Majors. Readers do this several ways, and each way is a ``Convention``:

- ``deck``: ``"majors"`` (a spread from the 22 Majors alone) or ``"full"`` (from all 78).
- ``courts`` (full deck only): ``"zero"``, or ``"11-14"`` (Valet 11, Cavalier 12, Reine 13,
  Roi 14). A pip counts its pips, As 1 to Dix 10. A Major counts its number.
- ``mat``: Le Mat counts 0 or 22.
- ``reduction``: ``"mod22"``, the proof's (the total mod 22, 0 being Le Mat), or ``"digits"``,
  readers' (Wirth's tirage en croix, Jodorowsky's sum): while the total is too big to name a
  Major it is replaced by the sum of its digits. Too big is over 22 when Le Mat counts 22, so 22
  is Le Mat, and over 21 when it counts 0, so 22 reduces to IIII (``Convention.top``).
  A result of 0 (a total of 0) or 22 is Le Mat.

Reversals change no total, so no count here depends on them: with reversals every spread's count
is multiplied by the same 2**k.

The even quint is the Lehmer-rank quint (``Tarot_quint_distribution_proof.md`` §2): from the
spread in the order drawn, each card's rank among the cards still in the deck, ``r_1 .. r_k``,
gives ``((7 r_1 + r_2 + ... + r_k) mod 21) + 1``, one of the 21 numbered Majors, I to XXI. Le Mat,
which has no number, is never the quint, though it stays in
the deck and counts in the ranks. It is exactly 1 in 21 for 2 to 78 cards from the full deck
(Theorem 2) and 2 to 22 from the Majors (Theorem 6), with the
one weight 7 for both; one card from either can't be (Theorem 3).

Every count is exact: an integer count of the spreads that give each Major, out of ``C(n, k)``
spreads (the traditional quint doesn't depend on order) or ``P(n, k)`` (the even quint does).
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from math import comb, perm
from typing import Iterable, Literal, Sequence

from .cards import DECK, N_MAJORS, Card, major

Deck = Literal["majors", "full"]
Courts = Literal["zero", "11-14"]
Reduction = Literal["mod22", "digits"]

DECKS: tuple[Deck, ...] = ("majors", "full")
LE_MAT = major(0)


@dataclass(frozen=True)
class Convention:
    deck: Deck
    mat: int
    reduction: Reduction
    courts: Courts | None = None
    ceiling: int | None = None

    @property
    def top(self) -> int:
        """The largest total a digit sum leaves alone: 22 when Le Mat counts 22, so that 22 is Le
        Mat; 21 when it counts 0, so that 22 reduces to 4, IIII (a total of 22
        reduces to IIII unless Le Mat is XXII). An explicit ``ceiling`` overrides it."""
        if self.ceiling is not None:
            return self.ceiling
        return 22 if self.mat == 22 else 21

    def __post_init__(self) -> None:
        if self.deck not in DECKS:
            raise ValueError(f"deck is majors or full, not {self.deck!r}")
        if self.mat not in (0, 22):
            raise ValueError(f"Le Mat counts 0 or 22, not {self.mat!r}")
        if self.reduction not in ("mod22", "digits"):
            raise ValueError(f"reduction is mod22 or digits, not {self.reduction!r}")
        if (self.deck == "full") != (self.courts is not None):
            raise ValueError("courts are given for the full deck, and only for it")
        if self.courts not in (None, "zero", "11-14"):
            raise ValueError(f"courts are zero or 11-14, not {self.courts!r}")
        if self.ceiling is not None and self.ceiling < 9:
            raise ValueError("a digit sum can't reduce below 9")

    @property
    def key(self) -> str:
        """``majors/mat22/digits``, ``full/courts11-14/mat0/mod22``: the id in the vectors."""
        parts = [self.deck]
        if self.courts:
            parts.append(f"courts{'0' if self.courts == 'zero' else self.courts}")
        parts.append(f"mat{self.mat}")
        parts.append(self.reduction if self.ceiling is None or self.reduction == "mod22"
                     else f"digits{self.ceiling}")
        return "/".join(parts)

    @property
    def description(self) -> str:
        deck = "22 Majors" if self.deck == "majors" else "78 cards"
        courts = {"zero": ", courts 0", "11-14": ", courts 11-14", None: ""}[self.courts]
        reduction = "mod 22" if self.reduction == "mod22" else (
            "digit sums" if self.ceiling is None else f"digit sums to {self.ceiling}")
        return f"{deck}{courts}, Le Mat {self.mat}, {reduction}"


CONVENTIONS: tuple[Convention, ...] = tuple(
    Convention(deck, mat, reduction, courts)
    for deck in DECKS
    for courts in ((None,) if deck == "majors" else ("zero", "11-14"))
    for mat in (0, 22)
    for reduction in ("digits", "mod22")
)


def deck_cards(deck: Deck) -> tuple[Card, ...]:
    return DECK[:N_MAJORS] if deck == "majors" else DECK


def value(card: Card, conv: Convention) -> int:
    """What the card counts for in the sum."""
    if card.is_major:
        return conv.mat if card.index == 0 else card.index
    if conv.deck == "majors":
        raise ValueError(f"{card.label} is not a Major")
    rank = card.index % 14
    if rank < 10:
        return rank + 1
    return 0 if conv.courts == "zero" else rank + 1


def digit_sum(n: int) -> int:
    return sum(map(int, str(n)))


def reduction_steps(total: int, conv: Convention) -> list[int]:
    """The total and each number it is reduced to, the last being the quint's number."""
    if conv.reduction == "mod22":
        return [total] if total < 22 else [total, total % 22]
    steps = [total]
    while steps[-1] > conv.top:
        steps.append(digit_sum(steps[-1]))
    return steps


def reduce_total(total: int, conv: Convention) -> int:
    return reduction_steps(total, conv)[-1]


def card_of(number: int) -> Card:
    """The Major a reduced number names: 0 and 22 are both Le Mat."""
    return major(number % 22)


def _check_spread(cards: Sequence[Card], deck: Deck) -> None:
    if not cards:
        raise ValueError("a spread has at least one card")
    if len(set(cards)) != len(cards):
        raise ValueError("a card appears twice in the spread")
    if deck == "majors" and not all(c.is_major for c in cards):
        raise ValueError("a spread from the 22 Majors holds only Majors")


def traditional_quint(cards: Sequence[Card], conv: Convention) -> Card:
    _check_spread(cards, conv.deck)
    return card_of(reduce_total(sum(value(c, conv) for c in cards), conv))


# --- exact counts -------------------------------------------------------------------------------


@lru_cache(maxsize=None)
def _subset_sums(values: tuple[tuple[int, int], ...]) -> tuple[dict[int, int], ...]:
    """For a multiset of card values as ``(value, how many cards)``, ``result[k][s]`` is the number
    of k-card subsets whose values add to s. Cards of equal value are taken t at a time, in
    ``C(m, t)`` ways, so this is exact and fast."""
    n = sum(m for _, m in values)
    table: list[dict[int, int]] = [dict() for _ in range(n + 1)]
    table[0][0] = 1
    seen = 0
    for v, m in values:
        new: list[dict[int, int]] = [dict() for _ in range(n + 1)]
        for k in range(seen + 1):
            for s, ways in table[k].items():
                for t in range(m + 1):
                    row = new[k + t]
                    key = s + t * v
                    row[key] = row.get(key, 0) + ways * comb(m, t)
        table = new
        seen += m
    return tuple(table)


def _value_multiset(values: Iterable[int]) -> tuple[tuple[int, int], ...]:
    return tuple(sorted(Counter(values).items()))


def total_counts(conv: Convention, k: int) -> dict[int, int]:
    """How many k-card spreads give each unreduced total."""
    cards = deck_cards(conv.deck)
    if not 1 <= k <= len(cards):
        raise ValueError(f"a spread from {len(cards)} cards has 1 to {len(cards)} cards")
    return _subset_sums(_value_multiset(value(c, conv) for c in cards))[k]


def counts(conv: Convention, k: int) -> list[int]:
    """How many of the ``C(n, k)`` k-card spreads give each Major as quint, by the Major's index."""
    out = [0] * N_MAJORS
    for total, ways in total_counts(conv, k).items():
        out[card_of(reduce_total(total, conv)).index] += ways
    return out


def spreads(deck: Deck, k: int) -> int:
    """The number of unordered k-card spreads, ``C(n, k)``."""
    return comb(len(deck_cards(deck)), k)


def distribution(conv: Convention, k: int) -> list[Fraction]:
    whole = spreads(conv.deck, k)
    return [Fraction(c, whole) for c in counts(conv, k)]


def odds(card: Card, conv: Convention, k: int) -> Fraction:
    """The chance that a random k-card spread gives this card as quint."""
    return Fraction(counts(conv, k)[card.index], spreads(conv.deck, k))


# --- the even quint (Lehmer ranks) --------------------------------------------------------------

EVEN_MODULUS = 21  # the numbered Majors, I to XXI
FIRST_WEIGHT = 7


def canonical_id(card: Card, deck: Deck) -> int:
    """The card's place in the canonical order (``cards.py``): the Majors 0-21, then the minors."""
    if deck == "majors" and not card.is_major:
        raise ValueError(f"{card.label} is not a Major")
    return card.index if card.is_major else N_MAJORS + card.index


def lehmer_ranks(cards: Sequence[Card], deck: Deck) -> list[int]:
    """Each card's 0-based index among the cards still in the deck when it was drawn."""
    _check_spread(cards, deck)
    ids = [canonical_id(c, deck) for c in cards]
    return [u - sum(1 for earlier in ids[:i] if earlier < u) for i, u in enumerate(ids)]


def _even_major(residue: int) -> Card:
    """The numbered Major a residue mod 21 names: 0 is I, 20 is XXI."""
    return major(residue % EVEN_MODULUS + 1)


def lehmer_quint(cards: Sequence[Card], deck: Deck) -> Card:
    """The even quint of a spread in the order drawn (§2.1). One card has none (Theorem 3): draw
    a second, or see ``rejection_quint``."""
    if len(cards) == 1:
        raise ValueError("one card can't give an exactly even quint: draw a second card")
    ranks = lehmer_ranks(cards, deck)
    return _even_major(FIRST_WEIGHT * ranks[0] + sum(ranks[1:]))


def rejection_quint(card: Card, deck: Deck = "full") -> Card | None:
    """One card, made exactly even by redrawing (§3): from 78, canonical ids 0-62 give the
    Major numbered their id mod 21, plus one, and 63-77 (15 cards in 78) give None, a redraw;
    from the 22 Majors, Le Mat to XX give I to XXI, and XXI (1 in 22) a redraw."""
    u = canonical_id(card, deck)
    n = len(deck_cards(deck))
    return _even_major(u) if u < n - n % EVEN_MODULUS else None


def lehmer_counts(deck: Deck, k: int) -> list[int]:
    """How many of the ``P(n, k)`` ordered k-card spreads give each Major as the Lehmer quint.

    Computed from Lemma 1, that the ranks are independent and ``r_i`` uniform on ``0 .. n-i``: the
    tests check the lemma by enumerating every ordered spread of up to three cards, and this
    against that enumeration."""
    n = len(deck_cards(deck))
    if not 1 <= k <= n:
        raise ValueError(f"a spread from {n} cards has 1 to {n} cards")
    m = EVEN_MODULUS
    out = [0] * m
    for r in range(n):
        out[(FIRST_WEIGHT * r) % m] += 1
    for i in range(2, k + 1):
        step = [0] * m
        for r in range(n - i + 1):
            step[r % m] += 1
        out = [sum(out[(x - y) % m] * step[y] for y in range(m)) for x in range(m)]
    return [0] + out  # by the Major's index: Le Mat never, then I to XXI


def ordered_spreads(deck: Deck, k: int) -> int:
    """The number of ordered k-card spreads, ``P(n, k)``."""
    return perm(len(deck_cards(deck)), k)
