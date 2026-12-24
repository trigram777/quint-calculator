import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart' hide Card;
import 'package:quint/engine/engine.dart';
import 'package:quint/main.dart';
import 'package:quint/screens/calculator_screen.dart';
import 'package:quint/text.dart' as text;
import 'package:quint/ui/card_image.dart';

Future<void> start(WidgetTester tester) async {
  tester.view.physicalSize = const Size(1080, 2400);
  tester.view.devicePixelRatio = 2.625;
  addTearDown(tester.view.reset);
  await tester.pumpWidget(const QuintApp());
  await tester.pumpAndSettle();
}

Future<void> pick(WidgetTester tester, Card card) async {
  final scrollable = find.descendant(
    of: find.byKey(const Key('picker')),
    matching: find.byType(Scrollable),
  );
  // From the top each time: scrollUntilVisible only scrolls one way.
  tester.state<ScrollableState>(scrollable).position.jumpTo(0);
  await tester.pump();
  final tile = find.byKey(Key('pick-${card.id}'));
  await tester.scrollUntilVisible(tile, 200, scrollable: scrollable);
  await tester.pumpAndSettle(); // lay out the scroll before tapping
  await tester.tap(tile);
  await tester.pumpAndSettle();
}

Future<void> calculate(WidgetTester tester) async {
  await tester.tap(find.text(text.calculate));
  await tester.pumpAndSettle();
}

String? shownQuint(WidgetTester tester) {
  final f = find.byKey(const Key('quint'));
  return f.evaluate().isEmpty ? null : tester.widget<Text>(f).data;
}

void main() {
  // A tap that misses its card is a failure, not a warning.
  setUp(() => WidgetController.hitTestWarningShouldBeFatal = true);

  testWidgets('no quint shows until Calculate, in force from the third card', (tester) async {
    await start(tester);
    expect(find.text(text.emptyHint), findsOneWidget);
    expect(find.text(text.calculate), findsNothing);

    await pick(tester, major(18));
    expect(find.text(text.addMore(2)), findsOneWidget);
    await pick(tester, major(19));
    expect(find.text(text.addMore(1)), findsOneWidget);
    final button = find.widgetWithText(FilledButton, text.calculate);
    expect(tester.widget<FilledButton>(button).onPressed, isNull);

    for (final c in [major(5), major(9)]) {
      await pick(tester, c);
      expect(find.text(text.readyHint), findsOneWidget);
      expect(shownQuint(tester), isNull);
      expect(find.text(text.quintNote), findsNothing);
    }
    await calculate(tester);
    final spread = [major(18), major(19), major(5), major(9)];
    expect(shownQuint(tester), lehmerQuint(spread, Source.full)!.label);
    expect(find.text(text.spreadDone(4)), findsOneWidget);
    expect(find.text(text.quintNote), findsOneWidget);
    expect(button, findsNothing);
  });

  testWidgets('a calculated spread is final, and New spread starts again', (tester) async {
    await start(tester);
    final cards = [major(5), major(18), major(2)];
    for (final c in cards) {
      await pick(tester, c);
    }
    await calculate(tester);
    await pick(tester, major(7)); // no card can be added
    expect(find.text(text.spreadDone(3)), findsOneWidget);
    expect(shownQuint(tester), lehmerQuint(cards, Source.full)!.label);
    expect(find.text(text.undo), findsNothing);
    await tester.tap(find.text(text.newSpread));
    await tester.pumpAndSettle();
    expect(find.text(text.emptyHint), findsOneWidget);
    expect(shownQuint(tester), isNull);
    await pick(tester, major(7));
    expect(find.text(text.spreadCount(1, mostCards)), findsOneWidget);
  });

  testWidgets('Undo takes back the last card', (tester) async {
    await start(tester);
    for (final c in [major(5), major(18), major(2), major(9)]) {
      await pick(tester, c);
    }
    await tester.tap(find.text(text.undo));
    await tester.pumpAndSettle();
    await calculate(tester);
    expect(shownQuint(tester), lehmerQuint([major(5), major(18), major(2)], Source.full)!.label);
  });

  testWidgets('the order drawn counts, and a card is picked once', (tester) async {
    await start(tester);
    for (final c in [major(5), major(18), major(2)]) {
      await pick(tester, c);
    }
    await pick(tester, major(5)); // already in the spread: nothing happens
    expect(find.text(text.spreadCount(3, mostCards)), findsOneWidget);
    await calculate(tester);
    expect(shownQuint(tester), lehmerQuint([major(5), major(18), major(2)], Source.full)!.label);
    await tester.tap(find.text(text.newSpread));
    await tester.pumpAndSettle();
    for (final c in [major(18), major(5), major(2)]) {
      await pick(tester, c);
    }
    await calculate(tester);
    expect(shownQuint(tester), lehmerQuint([major(18), major(5), major(2)], Source.full)!.label);
  });

  testWidgets('twenty cards at most', (tester) async {
    await start(tester);
    final twenty = [for (var i = 0; i < mostCards; i++) major(i)];
    for (final c in twenty) {
      await pick(tester, c);
    }
    expect(find.text(text.spreadCount(20, mostCards)), findsOneWidget);
    await pick(tester, major(20)); // the spread is full: nothing happens
    expect(find.text(text.spreadCount(20, mostCards)), findsOneWidget);
    expect(find.text(text.fullHint), findsOneWidget);
    await calculate(tester);
    expect(shownQuint(tester), lehmerQuint(twenty, Source.full)!.label);
  });

  testWidgets('all 78 cards are offered, Majors first, with no switch', (tester) async {
    await start(tester);
    expect(find.byKey(const Key('source')), findsNothing);
    // A view tall enough to hold the whole picker, so every heading is laid out at once.
    tester.view.physicalSize = const Size(1080, 24000);
    await tester.pumpAndSettle();
    final ys = [
      for (final h in [text.majorsHeading, ...text.suitHeadings])
        tester.getTopLeft(find.text(h)).dy,
    ];
    expect(ys, [...ys]..sort());
    expect(find.byKey(const Key('pick-minor:55')), findsOneWidget); // the Roi de Deniers, last
    tester.view.physicalSize = const Size(1080, 2400);
    await tester.pumpAndSettle();
    final queen = minor(2 * 14 + 12); // Reine d'Épées
    final cards = [major(1), major(4), queen];
    for (final c in cards) {
      await pick(tester, c);
    }
    await calculate(tester);
    expect(shownQuint(tester), lehmerQuint(cards, Source.full)!.label);
  });

  testWidgets('a spread of Majors shows its quint from the 22 as well', (tester) async {
    // The Majors come first in the canonical order, so their ranks, and the quint, are the same
    // whichever the spread was drawn from.
    await start(tester);
    final cards = [major(7), major(13), major(21)];
    for (final c in cards) {
      await pick(tester, c);
    }
    await calculate(tester);
    expect(shownQuint(tester), lehmerQuint(cards, Source.majors)!.label);
    expect(shownQuint(tester), lehmerQuint(cards, Source.full)!.label);
  });

  testWidgets('Le Mat counts in the spread but is never the quint', (tester) async {
    await start(tester);
    // Le Mat, X, XV: ranks 0, 9, 13, whose sum mod 22 would be Le Mat;
    // now (7 * 0 + 9 + 13) mod 21, plus one, is II.
    final cards = [major(0), major(10), major(15)];
    for (final c in cards) {
      await pick(tester, c);
    }
    await calculate(tester);
    expect(lehmerRanks(cards, Source.full), [0, 9, 13]);
    expect(lehmerQuint(cards, Source.full), major(2));
    expect(shownQuint(tester), major(2).label);
  });

  testWidgets('the web version draws larger cards on a big window, not on a phone', (tester) async {
    addTearDown(tester.view.reset);
    tester.view.devicePixelRatio = 1;
    Future<List<double>> heights(Size window) async {
      tester.view.physicalSize = window;
      await tester.pumpWidget(
        MaterialApp(
          home: CalculatorScreen(key: UniqueKey(), web: true, onAbout: () {}),
        ),
      );
      final cards = [for (var i = 0; i < 3; i++) major(i)];
      for (final c in cards) {
        await pick(tester, c);
      }
      await calculate(tester);
      final quint = lehmerQuint(cards, Source.full)!;
      double height(Finder f) => tester.getSize(f.first).height;
      return [
        height(find.byWidgetPredicate((w) => w is CardImage && w.card == quint)),
        height(
          find.descendant(of: find.byKey(const Key('spread')), matching: find.byType(CardImage)),
        ),
      ];
    }

    expect(await heights(const Size(412, 915)), [132, 56]);
    expect(await heights(const Size(915, 412)), [132, 56]);
    expect(await heights(const Size(768, 1024)), [264, 84]);
    expect(await heights(const Size(1536, 760)), [264, 84]);
  });

  testWidgets('About gives the proof\'s address, the source\'s and the licenses', (tester) async {
    await start(tester);
    await tester.tap(find.byTooltip(text.about));
    await tester.pumpAndSettle();
    final list = find.byType(Scrollable).last;
    for (final address in [
      '${text.proofLead} ${text.proofAddress}',
      '${text.sourceLead} ${text.sourceAddress}',
    ]) {
      final shown = find.byWidgetPredicate(
        (w) => w is SelectableText && w.textSpan!.toPlainText() == address,
      );
      await tester.scrollUntilVisible(shown, 300, scrollable: list);
      expect(shown, findsOneWidget);
    }
    await tester.scrollUntilVisible(find.text(text.artLicense), 300, scrollable: list);
    expect(find.text(text.artLicense), findsOneWidget);
    await tester.tap(find.text(text.artLicense));
    await tester.pumpAndSettle();
    expect(find.textContaining('Attribution-NonCommercial-ShareAlike'), findsWidgets);
  });

  test('the version in text.dart is pubspec.yaml\'s', () {
    final m = RegExp(
      r'^version: (\S+)\+',
      multiLine: true,
    ).firstMatch(File('pubspec.yaml').readAsStringSync());
    expect(m!.group(1), text.appVersion);
  });
}
