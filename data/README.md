# Dades

## Què hi ha al repositori

`data/sample/` conté les dades reduïdes (~9 MB) amb què s'executen els notebooks sense descarregar res:

| Fitxer | Contingut |
|---|---|
| `sample/PlayerStatistics.csv.gz` | `PlayerStatistics.csv` des de la temporada 2015-16, només temporada regular, play-in i playoffs, i només les columnes que es fan servir |
| `sample/Players.csv.gz` | `Players.csv` només amb els jugadors d'aquest període i les columnes de posició, alçada, pes i draft |

Instantània de les dades: partits fins al **3 de desembre de 2026**.
El dataset de Kaggle s'actualitza cada dia; aquestes dades fixen una versió perquè els resultats siguin reproduïbles.

## Dataset complet (opcional)

El dataset complet ocupa ~1,9 GB (`PlayerStatistics.csv` sol fa ~390 MB) i no es puja a GitHub (límit de 100 MB per fitxer).

1. Descarrega'l de Kaggle: <https://www.kaggle.com/datasets/eoinamoore/historical-nba-data-and-player-box-scores>
2. Copia `PlayerStatistics.csv` i `Players.csv` dins d'aquesta carpeta `data/`. La resta de fitxers no es fan servir.

Si `data/PlayerStatistics.csv` existeix, el notebook el fa servir i hi aplica el mateix filtre (temporades, tipus de partit i columnes), de manera que el resultat és idèntic (funció `data_path()` de `src/config.py`).
