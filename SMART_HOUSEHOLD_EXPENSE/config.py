from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent

ASSETS_DIR = PROJECT_ROOT / "assets"
STYLE_FILE = ASSETS_DIR / "styles" / "style.qss"

APP_NAME = "NEBULA — Smart Household Finance"
APP_VERSION = "1.0.0"

CURRENCY_SYMBOL = "₹"

DEFAULT_WINDOW_WIDTH = 1440
DEFAULT_WINDOW_HEIGHT = 900
MIN_WINDOW_WIDTH = 1100
MIN_WINDOW_HEIGHT = 700
