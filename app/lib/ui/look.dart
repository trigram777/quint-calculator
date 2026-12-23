/// The look: Tarot-Ching's paper and ink, one serif, light or dark with the phone.
library;

import 'package:flutter/foundation.dart';
import 'package:material_ui/material_ui.dart';

/// Android's own serif; on the web, where a browser gives Flutter no fonts, the bundled Noto Serif
/// (`assets/fonts/`, Tarot-Ching's subsets).
const String serif = kIsWeb ? 'NotoSerif' : 'serif';

/// The license texts: Android's monospace; on the web, the bundled serif.
const String mono = kIsWeb ? serif : 'monospace';

class Look {
  final Brightness brightness;
  final Color paper;
  final Color ink;

  /// Secondary text and rules: ink, lighter.
  final Color faint;

  const Look({
    required this.brightness,
    required this.paper,
    required this.ink,
    required this.faint,
  });

  static Look of(BuildContext context) =>
      Theme.of(context).brightness == Brightness.dark ? looks[1] : looks[0];

  ThemeData theme() {
    final scheme = ColorScheme.fromSeed(
      seedColor: ink,
      brightness: brightness,
    ).copyWith(surface: paper, onSurface: ink, primary: ink, onPrimary: paper, outline: faint);
    return ThemeData(
      colorScheme: scheme,
      scaffoldBackgroundColor: paper,
      canvasColor: paper,
      dialogTheme: DialogThemeData(backgroundColor: paper),
      appBarTheme: AppBarTheme(
        backgroundColor: paper,
        foregroundColor: ink,
        elevation: 0,
        scrolledUnderElevation: 0,
      ),
      fontFamily: serif,
    );
  }
}

const List<Look> looks = [
  Look(
    brightness: Brightness.light,
    paper: Color(0xFFFBFAF6),
    ink: Color(0xFF1A1917),
    faint: Color(0xFF726E66), // 4.9:1 on the paper, past WCAG's 4.5
  ),
  Look(
    brightness: Brightness.dark,
    paper: Color(0xFF151412),
    ink: Color(0xFFE9E6DF),
    faint: Color(0xFF9A958B),
  ),
];
