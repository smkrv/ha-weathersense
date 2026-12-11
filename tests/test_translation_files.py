"""All translation files must expose identical key structures.

Regression (Devin Review): config_flow sets ``errors["base"] = "same_sensor"``
in the options step, which resolves ``options.error.same_sensor`` — a key that
only existed under ``config.error``. Missing keys render as raw identifiers,
so every locale must carry the same flattened key set.
"""

import json
import glob
import os

TRANSLATIONS_DIR = os.path.join(
    os.path.dirname(__file__), "..", "custom_components", "weathersense", "translations"
)


def _flatten(d, prefix=""):
    keys = set()
    for k, v in d.items():
        path = f"{prefix}.{k}" if prefix else k
        if isinstance(v, dict):
            keys |= _flatten(v, path)
        else:
            keys.add(path)
    return keys


def _read(path):
    # Explicit UTF-8: hi and zh-CN fail to decode under a non-UTF-8 locale
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _load_all():
    files = sorted(glob.glob(os.path.join(TRANSLATIONS_DIR, "*.json")))
    return {os.path.basename(f): _flatten(_read(f)) for f in files}


def test_all_locales_cover_every_language_in_integration():
    locales = _load_all()
    assert set(locales) == {
        "en.json",
        "ru.json",
        "de.json",
        "es.json",
        "hi.json",
        "zh-Hans.json",
        "cs.json",
    }
    assert not os.path.exists(os.path.join(TRANSLATIONS_DIR, "zh-CN.json"))


def test_all_translation_files_have_identical_keys():
    locales = _load_all()
    reference = locales["en.json"]
    for name, keys in locales.items():
        assert keys == reference, (
            f"{name} differs from en.json: "
            f"missing={sorted(reference - keys)} extra={sorted(keys - reference)}"
        )


def test_error_keys_exist_for_config_and_options():
    """Error keys raised in config/options steps must resolve in translations."""
    en = _read(os.path.join(TRANSLATIONS_DIR, "en.json"))
    assert "same_sensor" in en["config"]["error"]
    for key in ("same_sensor", "temperature_required", "humidity_required", "self_sensor"):
        assert key in en["options"]["error"]
