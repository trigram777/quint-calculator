/// The calculator: the spread in the order drawn, its even quint once Calculate ends the spread, and
/// the 78 cards to pick it from, Majors first (the Lehmer-rank quint alone, no odds, and no switch for what the spread
/// was drawn from, since a spread of Majors has the same quint from 22 or 78).
library;

import 'package:flutter/foundation.dart';
import 'package:material_ui/material_ui.dart' hide Card;

import '../engine/engine.dart';
import '../text.dart' as text;
import '../ui/card_image.dart';
import '../ui/look.dart';

/// A spread is three to twenty cards: Calculate is in force from the third, and the
/// picker stops at the twentieth.
const int fewestCards = 3;
const int mostCards = 20;

/// How large the cards are drawn: the quint's height, the spread's, and the picker's widest.
class _Sizes {
  final double quint;
  final double spread;
  final double pick;

  const _Sizes(this.quint, this.spread, this.pick);

  static const phone = _Sizes(132, 56, 68);

  /// The web version on a computer or a tablet: the picker's cards and the spread's half as large
  /// again, the quint's twice. A phone's browser keeps the phone's.
  static const large = _Sizes(264, 84, 102);
}

class CalculatorScreen extends StatefulWidget {
  final VoidCallback onAbout;

  /// The web version; a test passes its own.
  final bool web;

  const CalculatorScreen({super.key, required this.onAbout, this.web = kIsWeb});

  @override
  State<CalculatorScreen> createState() => _CalculatorScreenState();
}

class _CalculatorScreenState extends State<CalculatorScreen> {
  final List<Card> spread = [];

  /// Calculate was tapped: the spread is final and its quint shows. Until then none
  /// does: a quint shown early would be taken for the final result.
  bool calculated = false;

  void pick(Card card) {
    if (calculated || spread.contains(card) || spread.length >= mostCards) return;
    setState(() => spread.add(card));
  }

  void calculate() {
    if (spread.length < fewestCards) return;
    setState(() => calculated = true);
  }

  void clear() => setState(() {
    spread.clear();
    calculated = false;
  });

  @override
  Widget build(BuildContext context) {
    final look = Look.of(context);
    final window = MediaQuery.sizeOf(context);
    final large = widget.web && window.shortestSide >= 600;
    final sizes = large ? _Sizes.large : _Sizes.phone;
    final quint = _QuintPanel(
      spread: spread,
      calculated: calculated,
      look: look,
      height: sizes.quint,
      onCalculate: spread.length < fewestCards ? null : calculate,
    );
    final strip = _SpreadStrip(
      spread: spread,
      calculated: calculated,
      look: look,
      height: sizes.spread,
      onUndo: spread.isEmpty ? null : () => setState(() => spread.removeLast()),
      onClear: spread.isEmpty ? null : clear,
    );
    return Scaffold(
      appBar: AppBar(
        title: const Text(text.appTitle),
        actions: [
          IconButton(
            icon: const Icon(Icons.info_outline),
            tooltip: text.about,
            onPressed: widget.onAbout,
          ),
        ],
      ),
      body: SafeArea(
        child: Column(
          children: [
            // The large quint takes a computer's height, so there the spread goes beside it, and the
            // picker keeps its room.
            if (large && window.width >= 900)
              Row(
                children: [
                  Expanded(flex: 2, child: quint),
                  Expanded(flex: 3, child: strip),
                ],
              )
            else ...[
              quint,
              strip,
            ],
            Divider(height: 1, color: look.faint.withValues(alpha: 0.4)),
            Expanded(
              child: _Picker(
                spread: spread,
                look: look,
                widest: sizes.pick,
                onPick: calculated || spread.length >= mostCards ? null : pick,
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _QuintPanel extends StatelessWidget {
  final List<Card> spread;
  final bool calculated;
  final Look look;

  /// The card's.
  final double height;

  /// Null while the spread is too short.
  final VoidCallback? onCalculate;

  const _QuintPanel({
    required this.spread,
    required this.calculated,
    required this.look,
    required this.height,
    required this.onCalculate,
  });

  String get hint {
    if (spread.isEmpty) return text.emptyHint;
    if (spread.length < fewestCards) return text.addMore(fewestCards - spread.length);
    return spread.length < mostCards ? text.readyHint : text.fullHint;
  }

  @override
  Widget build(BuildContext context) {
    // Counted as drawn from all 78: for a spread of Majors that is the quint from the 22 as well.
    final quint = calculated ? lehmerQuint(spread, Source.full) : null;
    final theme = Theme.of(context).textTheme;
    final Widget words;
    if (quint == null) {
      words = Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        mainAxisSize: MainAxisSize.min,
        children: [
          Text(
            hint,
            key: const Key('hint'),
            style: theme.bodyLarge?.copyWith(color: look.faint),
          ),
          if (spread.isNotEmpty) ...[
            const SizedBox(height: 12),
            FilledButton(onPressed: onCalculate, child: const Text(text.calculate)),
          ],
        ],
      );
    } else {
      words = Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        mainAxisSize: MainAxisSize.min,
        children: [
          Text(text.quintHeading, style: theme.labelLarge?.copyWith(color: look.faint)),
          const SizedBox(height: 4),
          Semantics(
            label: quint.spokenLabel,
            excludeSemantics: true,
            child: Text(quint.label, key: const Key('quint'), style: theme.titleLarge),
          ),
          const SizedBox(height: 8),
          Text(text.quintNote, style: theme.bodySmall?.copyWith(color: look.faint)),
        ],
      );
    }
    // The words may run taller than the card (a long name, a large system font): the panel grows.
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
      child: Row(
        children: [
          SizedBox(
            width: height * cardAspect,
            height: height,
            child: quint == null
                ? Container(
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(height * 0.02),
                      border: Border.all(color: look.faint.withValues(alpha: 0.5)),
                    ),
                  )
                : CardImage(card: quint, height: height),
          ),
          const SizedBox(width: 16),
          Expanded(child: words),
        ],
      ),
    );
  }
}

class _SpreadStrip extends StatelessWidget {
  final List<Card> spread;
  final bool calculated;
  final Look look;

  /// Each card's.
  final double height;
  final VoidCallback? onUndo;
  final VoidCallback? onClear;

  const _SpreadStrip({
    required this.spread,
    required this.calculated,
    required this.look,
    required this.height,
    required this.onUndo,
    required this.onClear,
  });

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context).textTheme;
    return Padding(
      padding: const EdgeInsets.fromLTRB(16, 0, 8, 8),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Expanded(
                child: Text(
                  calculated
                      ? text.spreadDone(spread.length)
                      : text.spreadCount(spread.length, mostCards),
                  style: theme.labelLarge?.copyWith(color: look.faint),
                ),
              ),
              if (!calculated) TextButton(onPressed: onUndo, child: const Text(text.undo)),
              TextButton(onPressed: onClear, child: Text(calculated ? text.newSpread : text.clear)),
            ],
          ),
          SizedBox(
            height: height + 18,
            child: ListView.separated(
              key: const Key('spread'),
              scrollDirection: Axis.horizontal,
              reverse: false,
              itemCount: spread.length,
              separatorBuilder: (_, _) => const SizedBox(width: 6),
              itemBuilder: (context, i) => Semantics(
                label: '${i + 1}: ${spread[i].spokenLabel}',
                excludeSemantics: true,
                child: Column(
                  children: [
                    CardImage(card: spread[i], height: height),
                    Text('${i + 1}', style: theme.labelSmall?.copyWith(color: look.faint)),
                  ],
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }
}

class _Picker extends StatelessWidget {
  final List<Card> spread;
  final Look look;

  /// A card's greatest width.
  final double widest;

  /// Null when no card can be added: the spread is full, or calculated.
  final ValueChanged<Card>? onPick;

  const _Picker({
    required this.spread,
    required this.look,
    required this.widest,
    required this.onPick,
  });

  @override
  Widget build(BuildContext context) {
    final groups = <(String, List<Card>)>[
      (text.majorsHeading, deck.take(nMajors).toList()),
      for (var s = 0; s < 4; s++)
        (text.suitHeadings[s], [for (var r = 0; r < 14; r++) minor(s * 14 + r)]),
    ];
    final theme = Theme.of(context).textTheme;
    return CustomScrollView(
      key: const Key('picker'),
      slivers: [
        for (final (heading, cards) in groups) ...[
          SliverToBoxAdapter(
            child: Padding(
              padding: const EdgeInsets.fromLTRB(16, 14, 16, 8),
              child: Text(heading, style: theme.titleSmall),
            ),
          ),
          SliverPadding(
            padding: const EdgeInsets.symmetric(horizontal: 12),
            sliver: SliverGrid.builder(
              gridDelegate: SliverGridDelegateWithMaxCrossAxisExtent(
                maxCrossAxisExtent: widest,
                childAspectRatio: cardAspect,
                mainAxisSpacing: 8,
                crossAxisSpacing: 8,
              ),
              itemCount: cards.length,
              itemBuilder: (context, i) => _PickTile(
                card: cards[i],
                position: spread.indexOf(cards[i]) + 1,
                look: look,
                onPick: onPick,
              ),
            ),
          ),
        ],
        const SliverToBoxAdapter(child: SizedBox(height: 24)),
      ],
    );
  }
}

class _PickTile extends StatelessWidget {
  final Card card;

  /// Its place in the spread, 1 up; 0 if it isn't in it.
  final int position;
  final Look look;

  /// Null when no card can be added.
  final ValueChanged<Card>? onPick;

  const _PickTile({
    required this.card,
    required this.position,
    required this.look,
    required this.onPick,
  });

  @override
  Widget build(BuildContext context) {
    final picked = position > 0;
    return Semantics(
      button: !picked && onPick != null,
      label: picked ? '${card.spokenLabel}, ${text.inSpread(position)}' : card.spokenLabel,
      excludeSemantics: true,
      child: GestureDetector(
        key: Key('pick-${card.id}'),
        onTap: picked || onPick == null ? null : () => onPick!(card),
        child: LayoutBuilder(
          builder: (context, box) => Stack(
            alignment: Alignment.center,
            children: [
              Opacity(
                opacity: picked ? 0.25 : (onPick == null ? 0.5 : 1),
                child: CardImage(card: card, height: box.maxHeight),
              ),
              if (picked)
                CircleAvatar(
                  radius: 14,
                  backgroundColor: look.ink,
                  foregroundColor: look.paper,
                  child: Text('$position', style: const TextStyle(fontSize: 13)),
                ),
            ],
          ),
        ),
      ),
    );
  }
}
