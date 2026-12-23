# Quint Calculator

The quint, short for quintessence card, is the Major Arcanum derived from all the cards of a Tarot
spread. Added up and reduced the usual way, some cards come up far too often and others can't come
up at all: with three Majors, neither the Magician nor the Popess can ever be the quint. This
calculator, by Chris Coleman, gives each of the 21 numbered Majors exactly the same chance, for any
spread of three to twenty cards. It gives no meanings or prognostications.

- [What it is, with a chart](https://hepteract.com/quint/), and the APK
- [Use it in the browser](https://hepteract.com/quint/app/)
- [The proof](https://hepteract.com/quint/proof/), typeset

This repository holds the Android app, the reference engine in Python that specifies it, and the
proof.

## How it works

The calculator uses the order in which the cards were drawn, which adding throws away. Each card
counts its place among the cards still in the deck when it was drawn (its *Lehmer rank*): the first
has 78 possible places, the second 77, and so on, each equally likely. For ranks r₁ … rₖ the quint is

```
((7·r₁ + r₂ + … + rₖ) mod 21) + 1
```

one of I to XXI, each exactly 1 in 21, whether the spread is drawn from all 78 cards or from the 22
Majors alone. Le Mat has no number, so it counts in the spread but is never the quint.

For the Moon, the Sun and the Pope: 7 × 18 + 18 + 5 = 149, which leaves 2 after dividing by 21; add 1,
and the quint is III, the Empress.

The proof is in [`Tarot_quint_distribution_proof.md`](Tarot_quint_distribution_proof.md), and in
[`proof_additions.md`](proof_additions.md) for the digit sums readers use and for spreads of Majors
alone. Every claim is also a test that counts every case with exact fractions (`engine/tests/`).

## The app

Android 7 and later, offline: no internet access, no accounts, no analytics and no ads. The signed APK
is on [hepteract.com/quint](https://hepteract.com/quint/) and with each
[release](https://github.com/trigram777/quint-calculator/releases). The build is reproducible: the
same commit builds to the same bytes, apart from the signature. To build it yourself, see
[`app/README.md`](app/README.md).

## The reference engine

`engine/` is the specification, in Python with the standard library only
([its README](engine/README.md)). The app's Dart port must reproduce its outputs, which are written
out in `vectors/`.

```bash
cd engine
uv run quint "La Lune" "Le Soleil" "Le Pape"     # the quint every way readers reckon it, and the even one
uv run python -m quint.report                     # how uneven each way is
uv run pytest -q                                  # the proof and the counts, checked over every case
```

## Licenses

- **The code** is free software under the GNU General Public License, version 3 or (at your
  option) any later version: [`LICENSE`](LICENSE).
- **The card images** are the CBD Tarot de Marseille by Dr. Yoav Ben-Dov, www.cbdtarot.com,
  licensed CC BY-NC-SA 3.0. They were upscaled for
  [Tarot-Ching](https://github.com/trigram777/tarot-ching) and are shared under the same license
  ([`app/assets/cards/README.md`](app/assets/cards/README.md)). The non-commercial license is why the
  app is free, with no ads and no paid features.
- **The web version's text** is set in Noto Serif, under the SIL Open Font License
  (`app/assets/fonts/OFL-NotoSerif.txt`).
