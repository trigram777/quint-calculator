"""Print, as markdown, how uneven the traditional quint is under every convention.

    python -m quint.report                 # the usual sizes
    python -m quint.report --sizes 1-22    # chosen sizes

For each convention and spread size: the commonest quint, the rarest that can come up, the cards
that never can, and the unevenness (total variation from the even quint: the share of spreads
whose quint would have to change for every numbered Major to come up 1 time in 21, and Le Mat
never, as the even quint does). All exact
(``quint.py``); the percentages are rounded only for printing.
"""

from __future__ import annotations

import argparse
from fractions import Fraction

from .cards import major
from .quint import CONVENTIONS, Convention, deck_cards, distribution, lehmer_counts

DEFAULT_SIZES = (*range(1, 14), 15, 20, 21, 22, 30, 40, 50, 60, 70, 76, 77, 78)
EVEN = [Fraction(0)] + [Fraction(1, 21)] * 21  # the even quint: I to XXI, never Le Mat


def pct(f: Fraction) -> str:
    x = 100 * float(f)
    return f"{x:.2f}%" if x >= 0.1 or x == 0 else f"{x:.2g}%"


def short(index: int) -> str:
    return major(index).label


def row(conv: Convention, k: int) -> str:
    d = distribution(conv, k)
    top = max(range(22), key=lambda i: d[i])
    possible = [i for i in range(22) if d[i]]
    low = min(possible, key=lambda i: d[i])
    never = ", ".join(major(i).numeral or "0" for i in range(22) if not d[i]) or "none"
    uneven = sum(abs(p - e) for p, e in zip(d, EVEN)) / 2
    return (f"| {k} | {short(top)}, {pct(d[top])} | {short(low)}, {pct(d[low])} | {never} "
            f"| {pct(uneven)} |")


def table(conv: Convention, sizes) -> str:
    n = len(deck_cards(conv.deck))
    lines = [f"### {conv.description}", "",
             "| cards | commonest | rarest | never | uneven |", "|---|---|---|---|---|"]
    lines += [row(conv, k) for k in sizes if k <= n]
    return "\n".join(lines)


def parse_sizes(text: str) -> list[int]:
    out: list[int] = []
    for part in text.split(","):
        a, _, b = part.partition("-")
        out += list(range(int(a), int(b or a) + 1))
    return out


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--sizes", type=parse_sizes, default=DEFAULT_SIZES)
    args = ap.parse_args(argv)
    print("# How uneven the traditional quint is\n")
    even = all(lehmer_counts(deck, k)[0] == 0 and len(set(lehmer_counts(deck, k)[1:])) == 1
               for deck, n in (("full", 78), ("majors", 22)) for k in range(2, n + 1))
    print("A quint of 1 time in 21 is 4.76%. The even (Lehmer-rank) quint gives each Major from I "
          "to XXI exactly that, and Le Mat never, for 2 to 78 cards from the full deck and 2 to 22 "
          f"from the Majors (checked: {even}).\n")
    for conv in CONVENTIONS:
        print(table(conv, args.sizes))
        print()


if __name__ == "__main__":
    main()
