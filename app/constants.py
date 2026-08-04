from pathlib import Path

APP_NAME = "OpenModelica Desktop Runner"

WINDOW_WIDTH = 900
WINDOW_HEIGHT = 650

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_DIR = PROJECT_ROOT / "compiled_model"
LOGS_DIR = PROJECT_ROOT / "logs"
ASSETS_DIR = PROJECT_ROOT / "assets"
SCREENSHOTS_DIR = PROJECT_ROOT / "screenshots"

DEFAULT_EXECUTABLE = MODEL_DIR / "TwoConnectedTanks.exe"