from pathlib import Path

# Arrel del projecte (src/ és un nivell per sota)
ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
MODELS_DIR = ROOT / "models"

# Llavor única per a tot el que sigui aleatori
SEED = 42

# Decisions de disseny (les ompliu quan les hàgiu pensat)
FIRST_SEASON = 2015      # temporades antigues descartades (joc diferent, més NaN)
TEST_START = "2023-10-01"  # tot el que sigui posterior és test (provisional)