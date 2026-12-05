# Predicció de victòries a l'NBA · Cas Kaggle APC 2026

**Autors:** Aleix · Pau

## Pregunta

Abans que comenci un partit de l'NBA, podem predir si guanyarà l'equip local?
Classificació binària amb target `homeWin` (1 = guanya el local). *(Pregunta provisional.)*

## Dades

- Dataset de Kaggle: [Historical NBA Data and Player Box Scores](https://www.kaggle.com/datasets/eoinamoore/historical-nba-data-and-player-box-scores) *(comproveu l'enllaç)*
- Partits de temporada regular, play-in i playoffs des de la temporada 2015-16.
- Al repositori hi ha una mostra reduïda a `data/sample/`; el dataset complet no es puja per mida. Vegeu [`data/README.md`](data/README.md).

## Estructura

```
├── data/
│   ├── README.md          com obtenir les dades
│   └── sample/            mostra reduïda versionada (~3 MB)
├── notebooks/
│   └── 01_exploration.ipynb   exploració de dades (EDA)
├── src/
│   ├── config.py          rutes, llavor i decisions comunes
│   └── make_sample.py     genera data/sample/ a partir del dataset complet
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

No cal descarregar res: el notebook fa servir la mostra de `data/sample/`. La llavor (`SEED = 42`) és a `src/config.py`.

## Resultats principals

*(Per completar quan hi hagi el notebook de models.)*

- L'equip local guanya el ~56,5 % dels partits: la baseline "guanya sempre el local" fa ~55 % d'accuracy al test.
- Atributs com `seasonWins` o les estadístiques del mateix partit són **fuites de dades** i s'exclouen.

## Declaració d'ús d'IA

- Claude (Anthropic): suport en la redacció del notebook d'exploració i en l'organització del repositori.
