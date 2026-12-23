"""The launcher icon: the cross of five, four card outlines in Wirth's cross and the quint filled in
the middle, ink on paper.

    python3 art/icon.py        (from the repo root; Pillow)

One geometry, in the adaptive icon's 108 units, writes everything, as Tarot-Ching's art/icon.py:

- the adaptive icon (Android 8 and later), in `app/android/app/src/main/res/`: the paper as its
  background, the cross as a vector foreground, and the cross in one tone as the monochrome layer
  that Android 13's themed icons tint;
- the PNG icons for Android 7, which has no adaptive icons: the icon cut to a circle, at each
  density;
- the web version's, in `app/web/`: the favicon and the manifest's icons, the square that a
  launcher shows and the whole square for masking;
- `art/icon-512.png`: the square a launcher shows, at 512 px, for the page and a store;
- `art/icon-drafts/icon-check.png` (not in git): the icon as launchers crop it, to look at.
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / 'app/android/app/src/main/res'
WEB = ROOT / 'app/web'
ICON512 = ROOT / 'art/icon-512.png'
CHECK = ROOT / 'art/icon-drafts/icon-check.png'

PAPER, INK = '#FBFAF6', '#1A1917'

# In 108 units: a launcher shows the middle 72, and only a circle of 66 is sure to show. The cross
# reaches 16.85 across and 25.85 up from the centre, its corners inside that circle's 33.
UNIT = 108
W, H, GAP = 9.5, 15.5, 2.6  # a card, and the space between cards
STROKE, RADIUS = 1.4, 1.2
C = UNIT / 2


def cards():
    """(x0, y0, x1, y1, filled) for the five cards: left, right, top, bottom, then the quint."""
    spots = [(C - W - GAP, C), (C + W + GAP, C), (C, C - H - GAP), (C, C + H + GAP)]
    out = [(x - W / 2, y - H / 2, x + W / 2, y + H / 2, False) for x, y in spots]
    out.append((C - W / 2, C - H / 2, C + W / 2, C + H / 2, True))
    return out


def rounded(x0, y0, x1, y1, r):
    return (f'M{x0 + r:.3f},{y0:.3f}H{x1 - r:.3f}A{r},{r} 0 0 1 {x1:.3f},{y0 + r:.3f}'
            f'V{y1 - r:.3f}A{r},{r} 0 0 1 {x1 - r:.3f},{y1:.3f}H{x0 + r:.3f}'
            f'A{r},{r} 0 0 1 {x0:.3f},{y1 - r:.3f}V{y0 + r:.3f}A{r},{r} 0 0 1 {x0 + r:.3f},{y0:.3f}Z')


def vector(colour):
    """A 108 dp vector drawable: the outlines stroked (centred on the card's edge, as Pillow draws
    them inside it: so the path is inset by half the stroke), the quint filled."""
    h = STROKE / 2
    outlines = ''.join(rounded(a + h, b + h, c - h, d - h, RADIUS - h)
                       for a, b, c, d, filled in cards() if not filled)
    quint = ''.join(rounded(a, b, c, d, RADIUS) for a, b, c, d, filled in cards() if filled)
    return f'''<?xml version="1.0" encoding="utf-8"?>
<!-- Written by art/icon.py: the cross of five, the quint filled in the middle. -->
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp"
    android:viewportWidth="108" android:viewportHeight="108">
    <path android:strokeColor="{colour}" android:strokeWidth="{STROKE}" android:pathData="{outlines}" />
    <path android:fillColor="{colour}" android:pathData="{quint}" />
</vector>
'''


ADAPTIVE = '''<?xml version="1.0" encoding="utf-8"?>
<!-- Written by art/icon.py. -->
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background" />
    <foreground android:drawable="@drawable/ic_launcher_foreground" />
    <monochrome android:drawable="@drawable/ic_launcher_monochrome" />
</adaptive-icon>
'''

COLOUR = f'''<?xml version="1.0" encoding="utf-8"?>
<!-- Written by art/icon.py: the app's paper. -->
<resources>
    <color name="ic_launcher_background">{PAPER}</color>
</resources>
'''


def raster(px):
    """The whole 108 units at px, drawn 8x and reduced."""
    k = 8
    s = px * k / UNIT
    im = Image.new('RGB', (px * k, px * k), PAPER)
    d = ImageDraw.Draw(im)
    for a, b, c, e, filled in cards():
        box = [round(a * s), round(b * s), round(c * s) - 1, round(e * s) - 1]
        if filled:
            d.rounded_rectangle(box, radius=RADIUS * s, fill=INK)
        else:
            d.rounded_rectangle(box, radius=RADIUS * s, outline=INK, width=round(STROKE * s))
    return im.resize((px, px), Image.LANCZOS)


def shown(px):
    """The middle 72 units a launcher shows, at px."""
    big = raster(px * 3 // 2)
    n = big.width
    return big.crop((n // 6, n // 6, n - n // 6, n - n // 6)).resize((px, px), Image.LANCZOS)


def circle(im):
    k = 4
    m = Image.new('L', (im.width * k, im.height * k), 0)
    ImageDraw.Draw(m).ellipse([0, 0, m.width - 1, m.height - 1], fill=255)
    out = im.convert('RGBA')
    out.putalpha(m.resize(im.size, Image.LANCZOS))
    return out


def main():
    (RES / 'mipmap-anydpi-v26').mkdir(exist_ok=True)
    (RES / 'mipmap-anydpi-v26/ic_launcher.xml').write_text(ADAPTIVE)
    (RES / 'values/ic_launcher_background.xml').write_text(COLOUR)
    (RES / 'drawable/ic_launcher_foreground.xml').write_text(vector(INK))
    (RES / 'drawable/ic_launcher_monochrome.xml').write_text(vector('#FFFFFFFF'))
    # Android 7: 48 dp at each density.
    for name, px in [('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144),
                     ('xxxhdpi', 192)]:
        circle(shown(px)).save(RES / f'mipmap-{name}/ic_launcher.png', optimize=True)
    shown(512).save(ICON512, optimize=True)
    (WEB / 'icons').mkdir(parents=True, exist_ok=True)
    shown(64).save(WEB / 'favicon.png', optimize=True)
    for px in (192, 512):
        shown(px).save(WEB / f'icons/Icon-{px}.png', optimize=True)
        raster(px).save(WEB / f'icons/Icon-maskable-{px}.png', optimize=True)
    # To look at: the circle and the rounded square, at 96, 72 and 48.
    CHECK.parent.mkdir(exist_ok=True)
    sheet = Image.new('RGB', (40 + 120 * 6, 136), '#6E747A')
    for c, (px, shape) in enumerate([(p, s) for p in (96, 72, 48) for s in ('circle', 'square')]):
        icon = shown(px)
        m = Image.new('L', (px, px), 0)
        dm = ImageDraw.Draw(m)
        if shape == 'circle':
            dm.ellipse([0, 0, px - 1, px - 1], fill=255)
        else:
            dm.rounded_rectangle([0, 0, px - 1, px - 1], radius=px * 0.22, fill=255)
        sheet.paste(icon, (40 + 120 * c + (96 - px) // 2, 20 + (96 - px) // 2), m)
    sheet.save(CHECK)
    for p in sorted(RES.glob('*/ic_launcher*')) + [ICON512] + sorted(
            WEB.rglob('*.png')) + [CHECK]:
        print(p.relative_to(ROOT))


if __name__ == '__main__':
    main()
