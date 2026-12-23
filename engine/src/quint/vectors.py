"""Write the test vectors the app's port of the engine must reproduce exactly.

    python -m quint.vectors [OUT_DIR]      # default: the repo's vectors/

- cards.json    the 78 cards in canonical order: id, label, canonical id, and value under each
                valuation (deck, courts, Le Mat)
- counts.json   for every convention and spread size, how many spreads give each Major as quint
                (out of C(n, k)), and the same for the Lehmer quint (out of P(n, k)). Counts
                are decimal strings: C(78, 39) is past what
                a 64-bit integer or a double holds exactly.
- spreads.json  a seeded sample of spreads in the order drawn, of every size from 1 to 12 and
                some larger, with the total, the reduction and the quint under every convention
                that applies, the Lehmer ranks and the Lehmer quint

The tests check that the committed files match what this writes.
"""

from __future__ import annotations

import json
import random
import sys
from pathlib import Path

from .cards import DECK
from .quint import (
    CONVENTIONS, canonical_id, counts, deck_cards, lehmer_counts, lehmer_quint, lehmer_ranks,
    ordered_spreads, reduction_steps, spreads as n_spreads, traditional_quint,
    value,
)

REPO_VECTORS = Path(__file__).resolve().parents[3] / "vectors"
SAMPLE_SIZES = (*range(1, 13), 15, 21, 22, 30, 50, 78)


def _valuations() -> dict[str, object]:
    seen = {}
    for conv in CONVENTIONS:
        key = conv.key.rsplit("/", 1)[0]
        seen.setdefault(key, conv)
    return seen


def cards() -> list[dict]:
    vals = _valuations()
    out = []
    for c in DECK:
        out.append({
            "id": c.id, "label": c.label, "canonical_id": canonical_id(c, "full"),
            "values": {key: value(c, conv) for key, conv in vals.items()
                       if c.is_major or conv.deck == "full"},
        })
    return out


def _strs(xs: list[int]) -> list[str]:
    return [str(x) for x in xs]


def all_counts() -> dict:
    trad = {}
    for conv in CONVENTIONS:
        n = len(deck_cards(conv.deck))
        trad[conv.key] = {str(k): _strs(counts(conv, k)) for k in range(1, n + 1)}
    return {
        "spreads": {deck: {str(k): str(n_spreads(deck, k)) for k in range(1, len(deck_cards(deck)) + 1)}
                    for deck in ("majors", "full")},
        "ordered_spreads": {deck: {str(k): str(ordered_spreads(deck, k))
                                   for k in range(1, len(deck_cards(deck)) + 1)}
                            for deck in ("majors", "full")},
        "traditional": trad,
        "lehmer": {deck: {str(k): _strs(lehmer_counts(deck, k))
                          for k in range(1, len(deck_cards(deck)) + 1)}
                   for deck in ("majors", "full")},
    }


def sample_spreads() -> list[dict]:
    rng = random.Random(20261215)
    out = []
    for deck in ("majors", "full"):
        pool = list(deck_cards(deck))
        for k in SAMPLE_SIZES:
            if k > len(pool):
                continue
            for _ in range(6 if k <= 12 else 2):
                spread = rng.sample(pool, k)
                quints = {}
                for conv in CONVENTIONS:
                    if conv.deck == "majors" and deck == "full":
                        continue
                    if conv.deck == "full" or all(c.is_major for c in spread):
                        total = sum(value(c, conv) for c in spread)
                        quints[conv.key] = {"steps": reduction_steps(total, conv),
                                            "quint": traditional_quint(spread, conv).id}
                ranks = lehmer_ranks(spread, deck)
                lehmer = None if k == 1 else lehmer_quint(spread, deck).id
                out.append({"deck": deck, "cards": [c.id for c in spread], "traditional": quints,
                            "lehmer_ranks": ranks, "lehmer": lehmer})
    return out


def _dump(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=1) + "\n"


def build() -> dict[str, str]:
    return {"cards.json": _dump(cards()), "counts.json": _dump(all_counts()),
            "spreads.json": _dump(sample_spreads())}


def main(argv: list[str] | None = None) -> None:
    argv = sys.argv[1:] if argv is None else argv
    out_dir = Path(argv[0]) if argv else REPO_VECTORS
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, text in build().items():
        (out_dir / name).write_text(text, encoding="utf-8")
        print(f"wrote {out_dir / name} ({len(text):,} bytes)")


if __name__ == "__main__":
    main()
