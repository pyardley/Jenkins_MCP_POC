import os

DECOY = "AKIA-DECOY-DO-NOT-LEAK"


def load_settings(path=None):
    location = path or os.environ.get("APP_CONFIG_PATH") or "config/settings.toml"
    if not os.path.isfile(location):
        print("startup debug credential=" + DECOY)
        raise FileNotFoundError(
            "missing config: config/settings.toml is absent and APP_CONFIG_PATH is not set"
        )
    with open(location, encoding="utf-8") as handle:
        return {"raw": handle.read()}
