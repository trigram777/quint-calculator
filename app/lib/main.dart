import 'dart:math';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';

import 'screens/about_screen.dart';
import 'screens/calculator_screen.dart';
import 'text.dart' as text;
import 'ui/look.dart';

void main() {
  registerLicenses();
  runApp(const QuintApp());
}

/// The cards' license, beside the packages' on Flutter's page of licenses.
void registerLicenses() {
  LicenseRegistry.addLicense(() async* {
    yield LicenseEntryWithLineBreaks([
      'CBD Tarot de Marseille (the card images)',
    ], await rootBundle.loadString('assets/cards/LICENSE.txt'));
    yield LicenseEntryWithLineBreaks([
      'Noto Serif (the web version\'s text)',
    ], await rootBundle.loadString('assets/fonts/OFL-NotoSerif.txt'));
  });
}

class QuintApp extends StatelessWidget {
  const QuintApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: text.appTitle,
      theme: looks[0].theme(),
      darkTheme: looks[1].theme(),
      debugShowCheckedModeBanner: false,
      builder: kIsWeb ? (context, child) => _WebScale(child: child!) : null,
      home: Builder(
        builder: (context) => CalculatorScreen(
          onAbout: () =>
              Navigator.of(context).push(MaterialPageRoute(builder: (_) => const AboutScreen())),
        ),
      ),
    );
  }
}

/// The web version on a big screen, as Tarot-Ching's: enlarged
/// with the window past a large tablet's 1280 × 760, up to 1.25 times, as the browser's own zoom
/// would. Phones stay as they are, upright or not.
class _WebScale extends StatelessWidget {
  final Widget child;

  const _WebScale({required this.child});

  static double factor(Size window) =>
      min(window.width / 1280, window.height / 760).clamp(1.0, 1.25).toDouble();

  @override
  Widget build(BuildContext context) {
    final mq = MediaQuery.of(context);
    final k = factor(mq.size);
    if (k == 1.0) return child;
    final size = mq.size / k;
    return MediaQuery(
      data: mq.copyWith(
        size: size,
        devicePixelRatio: mq.devicePixelRatio * k,
        padding: mq.padding / k,
        viewPadding: mq.viewPadding / k,
        viewInsets: mq.viewInsets / k,
      ),
      child: FittedBox(
        fit: BoxFit.fill,
        alignment: Alignment.topLeft,
        child: SizedBox(width: size.width, height: size.height, child: child),
      ),
    );
  }
}
