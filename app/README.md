# Quint Calculator app

The Flutter app, for Android (`com.hepteract.quint`) and the web: a spread's even (Lehmer-rank)
quint, one of the Majors I to XXI and never Le Mat, the cards picked from all 78, Majors first. Its
engine, `lib/engine/`, is a port of the Lehmer-rank part of the Python one in `../engine/`, which is
the spec, and its tests check it against `../vectors/`.

## Building it

The release is built with Flutter 3.50.3, a JDK 21 and the Android SDK (platform 36). That Flutter
is pinned as the submodule `.flutter`; any other copy of the same version does as well. It must be
on a branch named `stable`: on any other, Flutter turns on features that change the APK.

```bash
git clone https://github.com/trigram777/quint-calculator
cd quint-calculator
git submodule update --init .flutter      # or use your own Flutter 3.50.3, from its stable channel
git -C .flutter checkout -B stable        # Flutter reads its channel from the branch's name
cd app
../.flutter/bin/flutter test              # the tests, the engine's included
../.flutter/bin/flutter build apk --release
```

The APK is `build/app/outputs/flutter-apk/app-release.apk`. Without a key of your own in
`android/key.properties` (`storeFile`, `storePassword`, `keyAlias`, `keyPassword`) it is signed with
the debug key.

**The build is reproducible.** The app has no plugins and no native code of its own, so a release's
tag builds to the same bytes as the published APK, wherever it is built. To compare the two, leaving
out the signature, with Tarot-Ching's
[`compare_apks.py`](https://github.com/trigram777/tarot-ching/blob/main/app/tool/compare_apks.py):

```bash
python3 compare_apks.py build/app/outputs/flutter-apk/app-release.apk quint-calculator-universal.apk
```

Published APKs are signed by CN=Hepteract; the certificate's SHA-256 (`apksigner verify
--print-certs`) is

```
8C:2A:A9:81:C4:D5:60:67:FD:F7:66:03:2D:46:83:4F:B5:C8:14:3D:1B:88:DD:C2:8C:A6:86:60:FE:83:39:79
```

For the web: `../.flutter/bin/flutter build web --release --no-web-resources-cdn`. It fetches nothing
from anyone else, and keeps nothing.

## What is where

- `lib/engine/`: `cards.dart` (from Tarot-Ching's app) and `quint.dart` (the ranks, the quint, and its
  exact counts in BigInt). The traditional quint isn't ported: the app doesn't show it.
- `lib/screens/calculator_screen.dart`: the spread in the order picked, its quint once Calculate ends
  it, and the picker. A spread of Majors has the same quint from the 22 or the 78, so there is no
  switch. `about_screen.dart`: About and the cards' license.
- `lib/text.dart`: every piece of text. `lib/ui/`: the look and the card image.
- `assets/cards/`: Tarot-Ching's 2x cards ([how they were made](assets/cards/README.md));
  `../engine/tests/test_art.py` checks each against the manifest. `assets/fonts/`: the web version's
  text font; Android has its own serif.
- `test/engine/vectors_test.dart` checks every vector; `proofs_test.dart` Theorems 2, 3 and 6 at every
  size; `test/screens/calculator_test.dart` the screens.

A change to the engine starts in Python: change it there, rewrite `../vectors/`, and port it here in
the same commit.
