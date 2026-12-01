from pathlib import Path
import os
import yaml
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")

def read_settings():
    with open(ROOT / "config.yaml", encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}

def credentials(settings):
    account = settings.get("account", {})
    return (
        os.getenv("ADMIN_EMAIL", account.get("email", "")),
        os.getenv("ADMIN_PASS", account.get("password", "")),
    )
