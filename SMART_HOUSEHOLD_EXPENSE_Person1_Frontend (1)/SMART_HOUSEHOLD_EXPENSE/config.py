from pathlib import Path

APP_NAME = "Smart Household"
APP_VERSION = "1.0.0"
BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
STYLES_DIR = ASSETS_DIR / "styles"
STYLE_FILE = STYLES_DIR / "style.qss"

# Shared display constants. Coordinate database/service constants with the team.
CURRENCY_SYMBOL = "₹"
DATE_FORMAT = "dd MMM yyyy"
DATETIME_FORMAT = "dd MMM yyyy, hh:mm AP"
WINDOW_MIN_WIDTH = 1050
WINDOW_MIN_HEIGHT = 680
SIDEBAR_WIDTH = 238
