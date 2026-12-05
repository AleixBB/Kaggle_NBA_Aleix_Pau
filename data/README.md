# Dades

## Què hi ha al repositori

`data/sample/` conté una **mostra reduïda** (~3 MB) que permet executar els notebooks sense descarregar res:

| Fitxer | Contingut |
|---|---|
| `sample/Games.csv.gz` | `Games.csv` sencer (tots els partits des de 1946) |
| `sample/TeamStatistics.csv.gz` | `TeamStatistics.csv` des de la temporada 2015-16 (`FIRST_SEASON`) |

Instantània de les dades: partits fins al **3 de desembre de 2026**.
El dataset de Kaggle s'actualitza cada dia; la mostra fixa una versió perquè els resultats siguin reproduïbles.

## Dataset complet (opcional)

El dataset complet ocupa ~1,9 GB (hi ha fitxers de 400-900 MB) i no es puja a GitHub (límit de 100 MB per fitxer).

1. Descarrega'l de Kaggle: <https://www.kaggle.com/datasets/eoinamoore/historical-nba-data-and-player-box-scores> *(comproveu l'enllaç)*
2. Descomprimeix els CSV directament dins d'aquesta carpeta `data/` (p. ex. `data/Games.csv`).
3. Si vols regenerar la mostra: `python src/make_sample.py`

Si `data/Games.csv` i `data/TeamStatistics.csv` existeixen, els notebooks els fan servir; si no, fan servir la mostra (funció `data_path()` de `src/config.py`).
