// The proof's theorems over every case, as ../engine/tests/ do: here, the even quint the app shows.
import 'package:flutter_test/flutter_test.dart';
import 'package:quint/engine/engine.dart';

BigInt orderedSpreads(int n, int k) {
  var p = BigInt.one;
  for (var i = 0; i < k; i++) {
    p *= BigInt.from(n - i);
  }
  return p;
}

List<BigInt> evenCounts(int n, int k) => [
  BigInt.zero,
  ...List.filled(21, orderedSpreads(n, k) ~/ BigInt.from(21)),
];

void main() {
  test('Theorem 2: exactly 1 in 21 over I-XXI for 2 to 78 cards from the full deck', () {
    for (var k = 2; k <= 78; k++) {
      expect(lehmerCounts(Source.full, k), evenCounts(78, k), reason: 'k=$k');
      expect(evenCounts(78, k)[1] * BigInt.from(21), orderedSpreads(78, k));
    }
  });

  test('Theorem 6: exactly 1 in 21 over I-XXI for 2 to 22 cards from the Majors', () {
    for (var k = 2; k <= 22; k++) {
      expect(lehmerCounts(Source.majors, k), evenCounts(22, k), reason: 'k=$k');
      expect(evenCounts(22, k)[1] * BigInt.from(21), orderedSpreads(22, k));
    }
  });

  test('Theorem 3: one card has no even quint', () {
    final c = lehmerCounts(Source.full, 1);
    expect([c[0], c[1], c[8], c[15]], [BigInt.zero, ...List.filled(3, BigInt.from(26))]);
    expect(lehmerQuint([major(5)], Source.full), isNull);
    expect(lehmerQuint([major(5)], Source.majors), isNull);
  });

  test('every ordered spread of two from 78, enumerated', () {
    final counts = List.filled(22, 0);
    for (final a in deck) {
      for (final b in deck) {
        if (a != b) counts[lehmerQuint([a, b], Source.full)!.index]++;
      }
    }
    expect(counts, [0, ...List.filled(21, 6006 ~/ 21)]);
  });

  test('every ordered spread of three from the Majors, enumerated', () {
    final majors = deck.take(22).toList();
    final counts = List.filled(22, 0);
    for (final a in majors) {
      for (final b in majors) {
        for (final c in majors) {
          if (a != b && b != c && a != c) counts[lehmerQuint([a, b, c], Source.majors)!.index]++;
        }
      }
    }
    expect(counts, [0, ...List.filled(21, 22 * 21 * 20 ~/ 21)]);
  });

  test('a spread of Majors has the same quint drawn from 22 or from 78', () {
    final majors = deck.take(22).toList();
    for (final a in majors) {
      for (final b in majors) {
        if (a == b) continue;
        expect(lehmerQuint([a, b], Source.majors), lehmerQuint([a, b], Source.full));
      }
    }
  });

  test('spreads that break the rules are errors', () {
    expect(() => lehmerRanks([major(3), major(3)], Source.majors), throwsArgumentError);
    expect(() => lehmerRanks([minor(3)], Source.majors), throwsArgumentError);
    expect(() => lehmerRanks([], Source.full), throwsArgumentError);
  });
}
