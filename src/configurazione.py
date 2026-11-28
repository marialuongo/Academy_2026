import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def leggi_configurazione():
    with (ROOT / 'config/configuratore.csv').open(encoding='utf-8-sig', newline='') as file:
        config = next(csv.DictReader(file, delimiter=';'))
    for chiave in config:
        if chiave.startswith('path_'):
            config[chiave] = ROOT / config[chiave]
    return config
