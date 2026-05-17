import os
from pathlib import Path
APP_NAME = "CheatChecker"
APP_VERSION = "v7.0.0"
APPDATA_DIR = Path(os.getenv("APPDATA", os.path.expanduser("~"))) / APP_NAME
def get_appdata_dir() -> Path:
    APPDATA_DIR.mkdir(parents=True, exist_ok=True)
    return APPDATA_DIR
