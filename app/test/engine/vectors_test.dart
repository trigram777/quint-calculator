// The port against the spec: every row of ../vectors/ (written by the Python engine,
// `uv run python -m quint.vectors`) must come out the same here.
import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:quint/engine/engine.dart';

Object? vectors(String name) => jsonDecode(File('../vectors/$name').readAsStringSync());

Source sourceOf(String deck) => deck == 'majors' ? Source.majors : Source.full;

void main() {
  test('cards.json: the 78 cards in canonical order', () {
    final rows = vectors('cards.json') as List;
    expect(rows.length, deck.length);
    for (var i = 0; i < rows.length; i++) {
      final row = rows[i] as Map, card = deck[i];
      expect(card.id, row['id']);
      expect(card.label, row['label'], reason: card.id);
      expect(canonicalId(card, Source.full), row['canonical_id'], reason: card.id);
      expect(Card.fromId(card.id), card);
    }
  });

  test('spreads.json: every sample spread\'s ranks and even quint', () {
    final rows = (vectors('spreads.json') as List).cast<Map>();
    expect(rows.length, greaterThan(100));
    for (final row in rows) {
      final source = sourceOf(row['deck'] as String);
      final cards = [for (final id in (row['cards'] as List).cast<String>()) Card.fromId(id)];
      expect(lehmerRanks(cards, source), row['lehmer_ranks'], reason: '${row['cards']}');
      expect(lehmerQuint(cards, source)?.id, row['lehmer'], reason: '${row['cards']}');
    }
  });

  test('counts.json: the even quint\'s counts at every size, from both decks', () {
    final lehmer = (vectors('counts.json') as Map)['lehmer'] as Map;
    for (final deckName in ['majors', 'full']) {
      final bySize = lehmer[deckName] as Map;
      final source = sourceOf(deckName);
      expect(bySize.length, source.size);
      for (final MapEntry(:key, :value) in bySize.entries) {
        final expected = [for (final s in (value as List).cast<String>()) BigInt.parse(s)];
        expect(lehmerCounts(source, int.parse(key as String)), expected, reason: '$deckName $key');
      }
    }
  });

  test('every card has its image in the art manifest', () {
    final manifest = jsonDecode(File('assets/cards/manifest.json').readAsStringSync()) as Map;
    final files = {for (final e in (manifest['files'] as List).cast<Map>()) e['file'] as String};
    expect(files.length, 79);
    for (final card in deck) {
      expect(files, contains('${card.artStem}.webp'), reason: card.id);
      expect(File('assets/cards/${card.artStem}.webp').existsSync(), isTrue, reason: card.id);
    }
  });
}
