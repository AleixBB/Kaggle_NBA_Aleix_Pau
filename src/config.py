from pathlib import Path

# Arrel del projecte (src/ és un nivell per sota)
ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
SAMPLE_DIR = DATA_DIR / "sample"   # dades reduïdes que SÍ es versionen a GitHub
MODELS_DIR = ROOT / "models"

# Llavor única per a tot el que sigui aleatori
SEED = 42

# Decisions de disseny
FIRST_SEASON = 2015        # temporades anteriors descartades (joc diferent)
TEST_START = "2023-10-01"  # tot el que sigui posterior és test


def data_path(nom):
    """Retorna el fitxer complet de data/ si existeix; si no, el reduït de data/sample/.

    El notebook aplica el mateix filtre (temporades i columnes) als dos, així que
    el resultat és idèntic amb el dataset complet de Kaggle o només amb el repositori.
    """
    complet = DATA_DIR / nom
    if complet.exists():
        return complet
    return SAMPLE_DIR / f"{nom}.gz"
