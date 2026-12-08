# Predicció dels punts d'un jugador de l'NBA · Cas Kaggle APC 2026

**Autors:** Aleix Benet Bach (1702609) i Pau Lage Martínez (1706571)

## Pregunta

Quants punts farà un jugador de l'NBA en el seu proper partit?
És una tasca de **regressió**, amb target `points`, i només es fa servir informació coneguda abans del partit (l'historial del jugador i del rival).

## Dades

- Dataset de Kaggle: [Historical NBA Data and Player Box Scores](https://www.kaggle.com/datasets/eoinamoore/historical-nba-data-and-player-box-scores)
- Fitxers utilitzats: `PlayerStatistics.csv` (un jugador en un partit) i `Players.csv` (posició).
- Temporades des de 2015-16; temporada regular, play-in i playoffs; només actuacions amb minuts > 0 (~305.000).
- Al repositori hi ha les dades reduïdes a `data/sample/` (~9 MB); el dataset complet no es puja per mida. Mireu [`data/README.md`](data/README.md).

## Estructura
Així hem decidit estructurar el nostre projecte:
```
├── data/
│   ├── README.md          com obtenir les dades
│   └── sample/            dades reduïdes versionades (~9 MB)
├── notebooks/
│   ├── 01_exploration.ipynb   exploració de dades (EDA)
│   └── 02_models.ipynb        models: baselines, 5 models, tria i avaluació al test
├── src/
│   └── config.py          rutes, llavor i decisions comunes
├── models/
│   └── gradient_boosting.joblib   model final entrenat (Pipeline de Gradient Boosting)
└── requirements.txt
```

## Com executar-ho

```bash
git clone https://github.com/AleixBB/Kaggle_NBA_Aleix_Pau.git
cd Kaggle_NBA_Aleix_Pau
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook notebooks/01_exploration.ipynb
jupyter notebook notebooks/02_models.ipynb
```


- No cal descarregar res: els notebooks fan servir `data/sample/` i donen els mateixos resultats que amb el dataset complet. La llavor (`SEED = 42`) és a `src/config.py`.

### Fer servir el model final sense reentrenar

`02_models.ipynb` desa el model triat a `models/gradient_boosting.joblib` (secció 10). És un `Pipeline` de scikit-learn ja entrenat amb totes les temporades de train (2015-16 a 2022-23):

```python
import joblib
model = joblib.load("models/gradient_boosting.joblib")
prediccions = model.predict(X)   # X: DataFrame amb els 19 atributs de la secció 2 del notebook
```

Els atributs s'han de calcular igual que al notebook, **només amb partits anteriors** al que es vol predir. Cal la mateixa versió de scikit-learn amb què s'ha desat (surt a la sortida de la cel·la).

## Resultats principals

Mètrica: **MAE** en punts. Validació creuada temporal de 4 plecs (es valida amb les temporades 2019-20 a 2022-23, entrenant sempre amb les anteriors).

| Model | MAE CV |
|---|---|
| **Gradient Boosting** (`absolute_error`) | **4,535** |
| Random Forest | 4,593 |
| Ridge | 4,602 |
| KNN | 4,628 |
| Arbre de decisió | 4,641 |
| Baseline: mitjana de la temporada fins ara | 4,709 |

**Test** (temporades 2023-24 en endavant, fet servir una sola vegada amb el model triat a la validació):

| | MAE | RMSE |
|---|---|---|
| Gradient Boosting | **4,50** | **5,99** |
| Baseline | 4,70 | 6,18 |

Millora de −0,20 punts de MAE (−4,2 %). L'error de test és pràcticament igual al de validació (4,535).

**Conclusions clau:**

- **Atributs:** gairebé tota la informació és al nivell recent del jugador (mitjana dels 10 últims partits, mitjana de la temporada i volum de tirs recent). El context del partit gairebé no aporta res.
- **On falla:** quan el jugador juga molts més minuts dels habituals (suplents que de cop juguen 40 minuts) o en partits excepcionals (83 punts d'Adebayo). Els minuts no es coneixen abans del partit. Tot i així, el 45 % de les prediccions s'equivoquen menys de 3 punts i el 65 % menys de 5.
- **Estabilitat:** l'error és estable a les 4 temporades del test (MAE entre 4,48 i 4,53), també a la que s'està jugant ara.
- **Pèrdua:** optimitzar amb la mateixa mètrica que avaluem (`absolute_error`) és el canvi que més millora el resultat.
- Les estadístiques del mateix partit (minuts, tirs) i les mitjanes que inclouen el partit són **fuites de dades** i s'exclouen.

## Declaració d'ús d'IA



- Chat GPT (OpenAI): suport en la redacció del notebook d'exploració i en l'organització del repositori.
- Claude (Anthropic): suport al notebook de models (`02_models.ipynb`) per escriure el codi, fer les figures i gràfics.
- Les decisions les hem pres nosaltres i hem revisat tots els resultats: la pregunta, la mètrica, el criteri per triar el model i què incloure-hi i què no.
