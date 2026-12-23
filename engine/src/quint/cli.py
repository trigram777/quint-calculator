"""quint: a spread's quint under every convention, its odds, and the even quint.

    quint "La Lune" "Le Soleil" "Le Pape"
    quint XVIII XVIIII V --deck full
    quint "Reine d'Épées" "3 of Cups" "Le Mat" --json

Give the cards in the order drawn: the traditional quint doesn't depend on it, the even quint
does. A spread of Majors alone is counted as drawn from the 22 Majors unless ``--deck full``
says it came from all 78; a spread with any minor is from all 78.
"""

from __future__ import annotations

import argparse
import json
import sys

from .cards import Card, parse_card
from .quint import (
    CONVENTIONS, Deck, counts, lehmer_quint, odds, reduction_steps, spreads, traditional_quint,
    value,
)


def pct(p) -> str:
    x = 100 * float(p)
    return f"{x:.2f}%" if x >= 0.1 or x == 0 else f"{x:.2g}%"


def describe(cards: list[Card], deck: Deck) -> dict:
    k = len(cards)
    rows = []
    for conv in CONVENTIONS:
        if conv.deck != deck:
            continue
        total = sum(value(c, conv) for c in cards)
        quint = traditional_quint(cards, conv)
        c = counts(conv, k)
        rows.append({
            "convention": conv.key, "description": conv.description,
            "values": [value(card, conv) for card in cards],
            "steps": reduction_steps(total, conv), "quint": quint.id, "label": quint.label,
            "odds": str(odds(quint, conv, k)), "percent": round(100 * float(odds(quint, conv, k)), 4),
            "never": [i for i in range(22) if not c[i]],
            "spreads": str(spreads(deck, k)),
        })
    even = None if k == 1 else lehmer_quint(cards, deck)
    return {"deck": deck, "cards": [c.id for c in cards], "traditional": rows,
            "even": None if even is None else {"quint": even.id, "label": even.label}}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("cards", nargs="+", help="the cards in the order drawn")
    ap.add_argument("--deck", choices=("majors", "full"),
                    help="what the spread was drawn from (default: the Majors if it holds only Majors)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        cards = [parse_card(s) for s in args.cards]
        deck: Deck = args.deck or ("majors" if all(c.is_major for c in cards) else "full")
        out = describe(cards, deck)
    except ValueError as e:
        print(f"quint: {e}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=1))
        return 0
    k = len(cards)
    source = "the 22 Majors" if deck == "majors" else "all 78 cards"
    print(f"{k} card{'s' if k > 1 else ''} from {source}: " + ", ".join(c.label for c in cards))
    print(f"An even quint gives each Major from I to XXI 1 time in 21 (4.76%), Le Mat never.\n")
    for r in out["traditional"]:
        steps = " → ".join(map(str, r["steps"]))
        print(f"  {r['description']:<46} {steps:>10}  {r['label']:<22} {pct(r['percent'] / 100):>7}")
    print()
    if out["even"]:
        print(f"  Even quint (Lehmer ranks, exactly 1 in 21): {out['even']['label']}")
    else:
        print("  Even quint: one card can't give one exactly: draw a second card.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
