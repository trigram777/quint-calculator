import json

from quint.cli import main


def test_text(capsys):
    assert main(["La Lune", "Le Soleil", "Le Pape"]) == 0
    out = capsys.readouterr().out
    assert "3 cards from the 22 Majors" in out and "42 → 6" in out and "Even quint" in out


def test_json(capsys):
    assert main(["La Lune", "Le Soleil", "Le Pape", "--json"]) == 0
    out = json.loads(capsys.readouterr().out)
    rows = {r["convention"]: r for r in out["traditional"]}
    assert rows["majors/mat22/digits"]["quint"] == "major:6"
    assert rows["majors/mat22/mod22"]["quint"] == "major:20"
    assert out["even"]["quint"].startswith("major:")


def test_minors_mean_the_full_deck(capsys):
    assert main(["Reine d'Épées", "--json"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["deck"] == "full" and out["even"] is None and len(out["traditional"]) == 8


def test_bad_card(capsys):
    assert main(["Knight of Cheese"]) == 2
    assert "unknown card" in capsys.readouterr().err
