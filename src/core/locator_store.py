from pathlib import Path
import yaml

class LocatorStore:
    def __init__(self, file_path=None):
        path = file_path or Path(__file__).resolve().parents[2] / "locators.yaml"
        with open(path, encoding="utf-8") as fh:
            self.data = yaml.safe_load(fh) or {}

    def get(self, group, name):
        value = self.data[group][name]
        if "=" in value:
            kind, selector = value.split("=", 1)
            return kind, selector
        return "css", value
