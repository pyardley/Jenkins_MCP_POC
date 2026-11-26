from sample_app.config_loader import load_settings


def test_settings_load():
    loaded = load_settings()
    assert "service_name" in loaded["raw"]
