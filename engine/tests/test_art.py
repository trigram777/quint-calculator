"""The app's cards are Tarot-Ching's 2x cards, unchanged: each file's sha256 is its manifest's."""

import hashlib
import json
from pathlib import Path

CARDS = Path(__file__).resolve().parents[2] / "app/assets/cards"


def test_every_card_matches_the_manifest():
    manifest = json.loads((CARDS / "manifest.json").read_text())
    files = manifest["files"]
    assert len(files) == 79
    for entry in files:
        data = (CARDS / entry["file"]).read_bytes()
        assert hashlib.sha256(data).hexdigest() == entry["sha256"], entry["file"]
    assert sorted(p.name for p in CARDS.glob("*.webp")) == sorted(e["file"] for e in files)
    assert manifest["license"] == "CC BY-NC-SA 3.0 Unported"
