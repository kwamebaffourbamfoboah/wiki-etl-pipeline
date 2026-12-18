import json
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
CONFIG_PATH = PROJECT_DIR / "config.json"

# settings that are file paths; relative ones are measured from the project folder
PATH_SETTINGS = ("raw_dir", "db_path")


def load_config():
    """Read config.json and turn relative paths into paths inside the project folder."""
    with open(CONFIG_PATH, encoding="utf-8") as f:
        config = json.load(f)

    for key in PATH_SETTINGS:
        path = Path(config[key])
        if not path.is_absolute():
            path = PROJECT_DIR / path
        config[key] = str(path)
    return config