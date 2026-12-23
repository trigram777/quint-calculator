/// The even quint: the Lehmer-rank quint (`Tarot_quint_distribution_proof.md` §2, and the additions' §5 for the
/// Majors alone).
///
/// A port of the Lehmer-rank part of `engine/src/quint/quint.py`, which is the spec. Each card's
/// rank is its 0-based place among the cards still in the deck when it was drawn, in the canonical
/// order (`cards.dart`); the quint is `((7 * r1 + r2 + ... + rk) mod 21) + 1`, one of the 21
/// numbered Majors, I to XXI. Le Mat, which has no number, is never the quint, though
/// it counts in the ranks. It is exactly 1 in 21 for 2 to 78 cards from the full deck and 2 to 22
/// from the Majors, with the one weight 7 for both; one card can't be (Theorem 3). The Majors come
/// first in the canonical order, so a spread of Majors has the same ranks, and the same quint,
/// whichever it was drawn from.
///
/// The traditional quint (face values, digit sums) isn't ported: the app doesn't
/// show it.
library;

import 'cards.dart';

/// What a spread was drawn from.
enum Source { majors, full }

extension SourceSize on Source {
  int get size => this == Source.majors ? nMajors : nMajors + nMinors;
}

/// The even quint is one of the 21 numbered Majors: a residue mod 21, plus one.
const int evenModulus = 21;
const int firstWeight = 7;

/// The fewest cards that give an even quint, from either source.
const int fewestForEven = 2;

/// The card's place in the canonical order: the Majors 0-21, then the minors.
int canonicalId(Card card, Source source) {
  if (source == Source.majors && !card.isMajor) {
    throw ArgumentError('${card.label} is not a Major');
  }
  return card.isMajor ? card.index : nMajors + card.index;
}

void _checkSpread(List<Card> cards, Source source) {
  if (cards.isEmpty) throw ArgumentError('a spread has at least one card');
  if (cards.toSet().length != cards.length) {
    throw ArgumentError('a card appears twice in the spread');
  }
  if (source == Source.majors && !cards.every((c) => c.isMajor)) {
    throw ArgumentError('a spread from the 22 Majors holds only Majors');
  }
}

/// Each card's 0-based index among the cards still in the deck when it was drawn.
List<int> lehmerRanks(List<Card> cards, Source source) {
  _checkSpread(cards, source);
  final ids = [for (final c in cards) canonicalId(c, source)];
  return [
    for (var i = 0; i < ids.length; i++) ids[i] - ids.take(i).where((e) => e < ids[i]).length,
  ];
}

/// The even quint of a spread in the order drawn; null for one card, which has none (Theorem 3).
Card? lehmerQuint(List<Card> cards, Source source) {
  if (cards.length < fewestForEven) return null;
  final r = lehmerRanks(cards, source);
  var q = firstWeight * r.first;
  for (final x in r.skip(1)) {
    q += x;
  }
  return major(q % evenModulus + 1);
}

/// How many of the P(n, k) ordered k-card spreads give each Major as the even quint, by the
/// Major's index (Le Mat's always 0), from Lemma 1 (the ranks are independent, r_i uniform on
/// 0 .. n-i). In BigInt: P(78, 78) is 78!.
List<BigInt> lehmerCounts(Source source, int k) {
  final n = source.size;
  if (k < 1 || k > n) throw RangeError.range(k, 1, n, 'k');
  const m = evenModulus;
  var out = List.filled(m, BigInt.zero);
  for (var r = 0; r < n; r++) {
    out[(firstWeight * r) % m] += BigInt.one;
  }
  for (var i = 2; i <= k; i++) {
    final step = List.filled(m, BigInt.zero);
    for (var r = 0; r <= n - i; r++) {
      step[r % m] += BigInt.one;
    }
    out = [
      for (var x = 0; x < m; x++)
        [for (var y = 0; y < m; y++) out[(x - y) % m] * step[y]].reduce((a, b) => a + b),
    ];
  }
  return [BigInt.zero, ...out];
}
