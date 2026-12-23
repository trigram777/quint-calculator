/// A card's image (Tarot-Ching's `CardImage`): rounded corners, a light shadow, decoded at the
/// size it is drawn.
library;

import 'package:flutter/widgets.dart';

import '../engine/engine.dart';

/// The cards' aspect ratio, width over height (the scans are 293 × 567).
const double cardAspect = 293 / 567;

String cardAsset(Card card) => 'assets/cards/${card.artStem}.webp';

class CardImage extends StatelessWidget {
  final Card card;
  final double height;

  const CardImage({super.key, required this.card, required this.height});

  @override
  Widget build(BuildContext context) {
    return Container(
      width: height * cardAspect,
      height: height,
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(height * 0.02),
        boxShadow: [
          BoxShadow(
            color: const Color(0x33000000),
            blurRadius: height * 0.015,
            offset: Offset(0, height * 0.006),
          ),
        ],
      ),
      clipBehavior: Clip.antiAlias,
      child: Image.asset(
        cardAsset(card),
        // A 2x card decodes to 2.6 MB at its own size; the picker shows 78 of them.
        cacheHeight: (height * MediaQuery.devicePixelRatioOf(context)).ceil(),
        fit: BoxFit.cover,
        filterQuality: FilterQuality.medium,
        excludeFromSemantics: true,
      ),
    );
  }
}
