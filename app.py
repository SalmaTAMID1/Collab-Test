import json
from pathlib import Path


def charger_fermes():
    chemin = Path(__file__).with_name("fermes.json")
    with chemin.open(encoding="utf-8") as fichier:
        return json.load(fichier)


if __name__ == "__main__":
    print(json.dumps(charger_fermes(), ensure_ascii=False, indent=2))
