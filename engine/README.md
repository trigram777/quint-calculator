# quint reference engine

The Python spec of the Quint Calculator: a spread's traditional quint under every convention, its
exact odds, and the even (Lehmer-rank) quint (`../Tarot_quint_distribution_proof.md`): one of
the Majors I to XXI, each exactly 1 in 21, never Le Mat. Standard
library only.

```bash
uv run quint "La Lune" "Le Soleil" "Le Pape"     # the quint under every convention, its odds, the even quint
uv run quint XVIII XVIIII V --deck full --json
uv run python -m quint.report                     # how uneven each convention is, as markdown
uv run pytest -q                                  # the proof and the counts, checked over every case
uv run python -m quint.vectors                    # rewrite ../vectors/ after a deliberate change
```

| module | what |
|---|---|
| `cards.py` | the 78 cards, names as printed on the CBD deck, parsing (copied from Tarot-Ching's engine) |
| `quint.py` | the conventions, values and reductions, the exact counts, the Lehmer-rank quint |
| `report.py` | the unevenness tables: commonest, rarest, never, total variation, by size |
| `cli.py` | `quint`: one spread under every convention |
| `vectors.py` | the expected outputs in `../vectors/` that the app's port must reproduce |

A **convention** is the deck (the 22 Majors, or all 78), the courts (0, or 11-14), Le Mat (0 or
22) and the reduction (mod 22, the proof's; or digit sums, readers': while over 22 with Le Mat 22, over 21 with Le Mat 0,
so that 22 is IIII): twelve in all.
Reversals change no total, so nothing here depends on them.

The tests: `test_proof.py` is the proof section by section; `test_digits.py` is its
additions' (digit sums, and the Majors alone); `test_counts.py` checks the exact counts
against brute-force enumeration of every spread; `test_vectors.py` fails if `../vectors/` is out
of date. Counts too many to enumerate come from exact subset-sum tables (`_subset_sums`) and, for
the even quint, from Lemma 1, which the tests check by enumeration up to three cards.
