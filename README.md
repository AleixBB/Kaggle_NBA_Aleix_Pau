# Predicció dels punts d'un jugador de l'NBA · Cas Kaggle APC 2026

**Autors:** Aleix · Pau

## Pregunta

Quants punts farà un jugador de l'NBA en el seu proper partit?
És una tasca de **regressió**, amb target `points`, i només es fa servir informació coneguda abans del partit (l'historial del jugador i del rival).

## Dades

- Dataset de Kaggle: [Historical NBA Data and Player Box Scores](https://www.kaggle.com/datasets/eoinamoore/historical-nba-data-and-player-box-scores)
- Fitxers utilitzats: `PlayerStatistics.csv` (un jugador en un partit) i `Players.csv` (posició).
- Temporades des de 2015-16; temporada regular, play-in i playoffs; només actuacions amb minuts > 0 (~305.000).
- Al repositori hi ha les dades reduïdes a `data/sample/` (~9 MB); el dataset complet no es puja per mida. Vegeu [`data/README.md`](data/README.md).

## Estructura

```
├── data/
│   ├── README.md          com obtenir les dades
│   └── sample/            dades reduïdes versionades (~9 MB)
├── notebooks/
│   ├── 01_exploration.ipynb   exploració de dades (EDA)
│   └── 02_models.ipynb        models (en construcció: pas 1, baselines)
├── src/
│   └── config.py          rutes, llavor i decisions comunes
├── models/                models entrenats (no es versionen)
└── requirements.txt
```

## Com executar-ho

```bash
git clone https://github.com/AleixBB/Kaggle_NBA_Aleix_Pau.git
cd Kaggle_NBA_Aleix_Pau
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook notebooks/01_exploration.ipynb
```

No cal descarregar res: el notebook fa servir `data/sample/`. La llavor (`SEED = 42`) és a `src/config.py`.

## Resultats principals

*(Per completar quan hi hagi el notebook de models.)*

- Mètrica: **MAE** en punts. Millor baseline (mitjana de punts de la temporada fins ara): MAE ≈ 4,71 en validació creuada temporal (4 temporades, 2019-20 a 2022-23).
- Les estadístiques del mateix partit (minuts, tirs) i les mitjanes que inclouen el partit són **fuites de dades** i s'exclouen.

## Declaració d'ús d'IA

- Claude (Anthropic): suport en la redacció del notebook d'exploració i en l'organització del repositori.
