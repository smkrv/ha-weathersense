"""Tests for comfort_translations.py — localized descriptions and methods."""

import pytest

from weathersense.comfort_translations import (
    COMFORT_DESCRIPTIONS_I18N,
    COMFORT_EXPLANATIONS_I18N,
    COMFORT_LEVEL_I18N,
    CALCULATION_METHOD_I18N,
    INDOOR_COMFORT_DESCRIPTIONS_I18N,
    INDOOR_COMFORT_EXPLANATIONS_I18N,
    get_comfort_level,
    get_comfort_description,
    get_comfort_explanation,
    get_calculation_method,
)
from weathersense.const import (
    COMFORT_EXTREME_COLD, COMFORT_VERY_COLD, COMFORT_COLD,
    COMFORT_COOL, COMFORT_SLIGHTLY_COOL, COMFORT_COMFORTABLE,
    COMFORT_SLIGHTLY_WARM, COMFORT_WARM, COMFORT_HOT,
    COMFORT_VERY_HOT, COMFORT_EXTREME_HOT,
)

INDOOR_COMFORT_LEVELS = [
    COMFORT_COLD, COMFORT_COOL, COMFORT_SLIGHTLY_COOL,
    COMFORT_COMFORTABLE, COMFORT_SLIGHTLY_WARM, COMFORT_WARM, COMFORT_HOT,
]

ALL_COMFORT_LEVELS = [
    COMFORT_EXTREME_COLD, COMFORT_VERY_COLD, COMFORT_COLD,
    COMFORT_COOL, COMFORT_SLIGHTLY_COOL, COMFORT_COMFORTABLE,
    COMFORT_SLIGHTLY_WARM, COMFORT_WARM, COMFORT_HOT,
    COMFORT_VERY_HOT, COMFORT_EXTREME_HOT,
]

ALL_METHODS = [
    "Heat Index", "Wind Chill",
    "Steadman Apparent Temperature", "Indoor Comfort Model",
]

SUPPORTED_LANGUAGES = ["en", "ru", "de", "es", "hi", "zh-CN", "cs"]


class TestComfortDescriptions:
    """All languages must have all comfort levels translated."""

    @pytest.mark.parametrize("lang", SUPPORTED_LANGUAGES)
    def test_all_levels_present(self, lang):
        descs = COMFORT_DESCRIPTIONS_I18N[lang]
        for level in ALL_COMFORT_LEVELS:
            assert level in descs, f"Missing {level} in {lang} descriptions"
            assert descs[level], f"Empty {level} in {lang} descriptions"

    @pytest.mark.parametrize("lang", SUPPORTED_LANGUAGES)
    def test_explanations_all_levels_present(self, lang):
        expls = COMFORT_EXPLANATIONS_I18N[lang]
        for level in ALL_COMFORT_LEVELS:
            assert level in expls, f"Missing {level} in {lang} explanations"
            assert expls[level], f"Empty {level} in {lang} explanations"


class TestComfortLevelTranslations:
    """All languages must have all comfort levels in COMFORT_LEVEL_I18N."""

    @pytest.mark.parametrize("lang", SUPPORTED_LANGUAGES)
    def test_all_levels_present(self, lang):
        levels = COMFORT_LEVEL_I18N[lang]
        for level in ALL_COMFORT_LEVELS:
            assert level in levels, f"Missing {level} in {lang} comfort levels"
            assert levels[level], f"Empty {level} in {lang} comfort levels"


class TestCalculationMethodTranslations:
    """All languages must have all methods translated."""

    @pytest.mark.parametrize("lang", SUPPORTED_LANGUAGES)
    def test_all_methods_present(self, lang):
        methods = CALCULATION_METHOD_I18N[lang]
        for method in ALL_METHODS:
            assert method in methods, f"Missing '{method}' in {lang}"
            assert methods[method], f"Empty '{method}' in {lang}"


class TestGetFunctions:
    """Test helper functions with fallback behavior."""

    def test_comfort_level_english(self):
        level = get_comfort_level(COMFORT_COMFORTABLE, "en")
        assert level == "Comfortable"

    def test_comfort_level_russian(self):
        level = get_comfort_level(COMFORT_COMFORTABLE, "ru")
        assert level == "Комфортно"

    def test_comfort_level_czech(self):
        level = get_comfort_level(COMFORT_COMFORTABLE, "cs")
        assert level == "Příjemně"

    def test_comfort_level_fallback(self):
        level = get_comfort_level(COMFORT_COMFORTABLE, "unknown")
        assert level == "Comfortable"

    def test_comfort_level_unknown_code(self):
        level = get_comfort_level("nonexistent", "en")
        assert level == "nonexistent"

    def test_english_fallback(self):
        """Unknown language falls back to English."""
        desc = get_comfort_description(COMFORT_COMFORTABLE, "xx")
        assert desc == "No Thermal Stress (Comfort)"

    def test_russian(self):
        desc = get_comfort_description(COMFORT_COMFORTABLE, "ru")
        assert "комфорт" in desc.lower()

    def test_czech(self):
        desc = get_comfort_description(COMFORT_COMFORTABLE, "cs")
        assert "komfort" in desc.lower()

    def test_explanation_fallback(self):
        expl = get_comfort_explanation(COMFORT_HOT, "unknown")
        assert "heat exhaustion" in expl.lower()

    def test_method_translation(self):
        method = get_calculation_method("Heat Index", "ru")
        assert method == "Индекс жары"

    def test_method_fallback(self):
        method = get_calculation_method("Heat Index", "unknown_lang")
        assert method == "Heat Index"

    def test_method_unknown_method_returns_original(self):
        method = get_calculation_method("Unknown Method", "en")
        assert method == "Unknown Method"

    def test_language_normalization(self):
        """zh_CN must resolve to the zh-CN table, not the English fallback."""
        desc = get_comfort_description(COMFORT_COMFORTABLE, "zh_CN")
        assert desc == COMFORT_DESCRIPTIONS_I18N["zh-CN"][COMFORT_COMFORTABLE]
        assert desc != COMFORT_DESCRIPTIONS_I18N["en"][COMFORT_COMFORTABLE]

    # Home Assistant reports Chinese as zh-Hans/zh-Hant (BCP-47 script
    # subtags); _LANG_ALIASES must map them to the shipped zh-CN table
    # instead of silently falling back to English.
    @pytest.mark.parametrize(
        "language",
        ["zh-Hans", "zh_Hans", "ZH-HANS", "zh-Hant", "zh"],
    )
    def test_chinese_variants_resolve_to_zh_cn(self, language):
        desc = get_comfort_description(COMFORT_COMFORTABLE, language)
        assert desc == COMFORT_DESCRIPTIONS_I18N["zh-CN"][COMFORT_COMFORTABLE]

        level = get_comfort_level(COMFORT_COMFORTABLE, language)
        assert level == COMFORT_LEVEL_I18N["zh-CN"][COMFORT_COMFORTABLE]

        method = get_calculation_method("Heat Index", language)
        assert method == CALCULATION_METHOD_I18N["zh-CN"]["Heat Index"]

    def test_regional_variant_resolves_to_base_language(self):
        """en-US has no exact table; the base language 'en' must match."""
        desc = get_comfort_description(COMFORT_COMFORTABLE, "en-US")
        assert desc == COMFORT_DESCRIPTIONS_I18N["en"][COMFORT_COMFORTABLE]

    def test_case_insensitive_match(self):
        """'RU' must resolve to the ru table, not the English fallback."""
        desc = get_comfort_description(COMFORT_COMFORTABLE, "RU")
        assert desc == COMFORT_DESCRIPTIONS_I18N["ru"][COMFORT_COMFORTABLE]

    @pytest.mark.parametrize("lang", SUPPORTED_LANGUAGES)
    def test_descriptions_differ_from_english(self, lang):
        """Non-English languages should have different descriptions."""
        if lang == "en":
            return
        en_desc = get_comfort_description(COMFORT_COMFORTABLE, "en")
        lang_desc = get_comfort_description(COMFORT_COMFORTABLE, lang)
        assert lang_desc != en_desc, f"{lang} description should differ from English"

    @pytest.mark.parametrize("lang", SUPPORTED_LANGUAGES)
    def test_outdoor_explanations_have_no_en_or_em_dashes(self, lang):
        for level, text in COMFORT_EXPLANATIONS_I18N[lang].items():
            assert "\u2013" not in text, f"En-dash in {lang}.{level}"
            assert "\u2014" not in text, f"Em-dash in {lang}.{level}"

    def test_russian_outdoor_hot_says_exhaustion_not_stroke(self):
        expl = get_comfort_explanation(COMFORT_HOT, "ru")
        assert "тепловое истощение" in expl
        assert "тепловой удар" not in expl

    @pytest.mark.parametrize(
        "language, expected_lang",
        [
            (None, "en"),
            ("", "en"),
            ("RU-RU", "ru"),
            ("DE-AT", "de"),
            ("zh-Hans-CN", "zh-CN"),
            ("zh-Hant-TW", "zh-CN"),
        ],
    )
    def test_normalize_lang_edge_cases(self, language, expected_lang):
        desc = get_comfort_description(COMFORT_COMFORTABLE, language)
        assert desc == COMFORT_DESCRIPTIONS_I18N[expected_lang][COMFORT_COMFORTABLE]


class TestIndoorComfortTranslations:
    """Issue #14: indoor context must never expose outdoor frostbite or heat-stroke texts."""

    @pytest.mark.parametrize("lang", SUPPORTED_LANGUAGES)
    def test_all_indoor_levels_present(self, lang):
        descs = INDOOR_COMFORT_DESCRIPTIONS_I18N[lang]
        expls = INDOOR_COMFORT_EXPLANATIONS_I18N[lang]
        for level in INDOOR_COMFORT_LEVELS:
            assert level in descs and descs[level]
            assert level in expls and expls[level]
            assert "\u2013" not in expls[level]
            assert "\u2014" not in expls[level]

    @pytest.mark.parametrize("lang", SUPPORTED_LANGUAGES)
    def test_indoor_cold_has_no_frostbite_or_cold_stress(self, lang):
        desc = get_comfort_description(COMFORT_COLD, lang, is_outdoor=False)
        expl = get_comfort_explanation(COMFORT_COLD, lang, is_outdoor=False)
        combined = f"{desc} {expl}".lower()
        for forbidden in ("frostbite", "cold stress", "kältestress", "erfrierungen", "обморожение", "холодовой стресс"):
            assert forbidden not in combined

    @pytest.mark.parametrize("lang", SUPPORTED_LANGUAGES)
    def test_indoor_hot_has_no_heat_exhaustion_or_stroke(self, lang):
        desc = get_comfort_description(COMFORT_HOT, lang, is_outdoor=False)
        expl = get_comfort_explanation(COMFORT_HOT, lang, is_outdoor=False)
        combined = f"{desc} {expl}".lower()
        for forbidden in ("heat exhaustion", "тепловой удар", "тепловое истощение"):
            assert forbidden not in combined

    def test_indoor_extreme_slug_falls_back_to_outdoor_table(self):
        desc = get_comfort_description(COMFORT_EXTREME_COLD, "en", is_outdoor=False)
        expl = get_comfort_explanation(COMFORT_EXTREME_COLD, "en", is_outdoor=False)
        assert desc == COMFORT_DESCRIPTIONS_I18N["en"][COMFORT_EXTREME_COLD]
        assert expl == COMFORT_EXPLANATIONS_I18N["en"][COMFORT_EXTREME_COLD]
