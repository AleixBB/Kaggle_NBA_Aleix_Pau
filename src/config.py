from pathlib import Path

# Arrel del projecte (src/ és un nivell per sota)
ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
SAMPLE_DIR = DATA_DIR / "sample"   # mostra reduïda que SÍ es versiona a GitHub
MODELS_DIR = ROOT / "models"

# Llavor única per a tot el que sigui aleatori
SEED = 42

# Decisions de disseny (les ompliu quan les hàgiu pensat)
FIRST_SEASON = 2015      # temporades antigues descartades (joc diferent, més NaN)
TEST_START = "2023-10-01"  # tot el que sigui posterior és test (provisional)


def data_path(nom):
    """Retorna el fitxer complet de data/ si existeix; si no, la mostra de data/sample/.

    Així el notebook funciona tant amb el dataset complet descarregat de Kaggle
    com només amb el que hi ha al repositori.
    """
    complet = DATA_DIR / nom
    if complet.exists():
        return complet
    return SAMPLE_DIR / f"{nom}.gz"
