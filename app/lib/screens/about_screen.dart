/// About: what the quint is, why the calculator's is even, the proof's address, the credits,
/// the source's address and the licenses.
library;

import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';

import '../text.dart' as text;
import '../ui/look.dart';

class AboutScreen extends StatelessWidget {
  const AboutScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final look = Look.of(context);
    final body = Theme.of(context).textTheme.bodyLarge?.copyWith(height: 1.45);
    Widget para(String s) => Padding(
      padding: const EdgeInsets.only(bottom: 14),
      child: Text(s, style: body),
    );
    // Selectable: the app opens no links.
    Widget address(String lead, String address) => Padding(
      padding: const EdgeInsets.only(bottom: 14),
      child: SelectableText.rich(
        TextSpan(
          style: body,
          children: [
            TextSpan(text: '$lead '),
            TextSpan(
              text: address,
              style: const TextStyle(fontWeight: FontWeight.w600),
            ),
          ],
        ),
      ),
    );
    Widget link(String label, VoidCallback onTap) => Align(
      alignment: Alignment.centerLeft,
      child: TextButton(
        onPressed: onTap,
        style: TextButton.styleFrom(foregroundColor: look.ink, padding: EdgeInsets.zero),
        child: Text(label),
      ),
    );
    return Scaffold(
      appBar: AppBar(title: const Text(text.about)),
      body: SafeArea(
        child: ListView(
          padding: const EdgeInsets.fromLTRB(20, 8, 20, 24),
          children: [
            for (final p in text.aboutParagraphs) para(p),
            address(text.proofLead, text.proofAddress),
            para(text.sobriety),
            para(text.credit),
            address(text.sourceLead, text.sourceAddress),
            link(
              text.artLicense,
              () => Navigator.of(context).push(
                MaterialPageRoute(
                  builder: (_) => const LicenseTextScreen(
                    title: text.artLicense,
                    asset: 'assets/cards/LICENSE.txt',
                  ),
                ),
              ),
            ),
            link(
              text.packageLicenses,
              () => showLicensePage(
                context: context,
                applicationName: text.appTitle,
                applicationVersion: text.appVersion,
              ),
            ),
            const SizedBox(height: 10),
            Text(text.version(text.appVersion), style: TextStyle(color: look.faint)),
          ],
        ),
      ),
    );
  }
}

/// A license's text, as bundled.
class LicenseTextScreen extends StatelessWidget {
  final String title;
  final String asset;

  const LicenseTextScreen({super.key, required this.title, required this.asset});

  @override
  Widget build(BuildContext context) {
    final look = Look.of(context);
    return Scaffold(
      appBar: AppBar(title: Text(title)),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(20),
          child: FutureBuilder<String>(
            future: rootBundle.loadString(asset),
            builder: (context, snap) => Text(
              snap.data ?? '',
              style: TextStyle(fontSize: 12.5, color: look.ink, height: 1.4, fontFamily: mono),
            ),
          ),
        ),
      ),
    );
  }
}
