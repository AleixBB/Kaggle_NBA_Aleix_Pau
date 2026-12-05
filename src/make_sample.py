"""Genera la mostra reduïda de dades que es versiona a GitHub (data/sample/).

Ús (des de l'arrel del projecte, amb el dataset complet de Kaggle a data/):
    python src/make_sample.py

- Games.csv: es guarda sencer (una fila per partit, ~11 MB -> ~2 MB comprimit).
- TeamStatistics.csv: només des de la temporada FIRST_SEASON (és l'única part que fa servir el projecte).
Els fitxers grans (PlayerStatistics*, PlayByPlay) no es fan servir i no es versionen.
"""
import pandas as pd

from config import DATA_DIR, SAMPLE_DIR, FIRST_SEASON

INICI = f"{FIRST_SEASON}-09-01"  # una temporada NBA comença a l'octubre


def main():
    SAMPLE_DIR.mkdir(parents=True, exist_ok=True)

    games = pd.read_csv(DATA_DIR / "Games.csv", low_memory=False)
    games.to_csv(SAMPLE_DIR / "Games.csv.gz", index=False, compression={"method": "gzip", "mtime": 0})

    team = pd.read_csv(DATA_DIR / "TeamStatistics.csv", low_memory=False)
    team = team[pd.to_datetime(team["gameDateTimeEst"], errors="coerce") >= INICI]
    team.to_csv(SAMPLE_DIR / "TeamStatistics.csv.gz", index=False, compression={"method": "gzip", "mtime": 0})

    data_max = pd.to_datetime(games["gameDateTimeEst"], errors="coerce").max().date()
    print(f"Mostra desada a {SAMPLE_DIR} | Games: {len(games):,} files | "
          f"TeamStatistics: {len(team):,} files | dades fins a {data_max}")


if __name__ == "__main__":
    main()
