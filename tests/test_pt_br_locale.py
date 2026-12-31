"""Regression tests for the initial Brazilian Portuguese locale."""

import json
from pathlib import Path

from open_navicat.i18n import set_language, t


def test_pt_br_locale_and_english_fallback():
    locale_path = Path(__file__).resolve().parents[1] / "open_navicat" / "i18n"
    english = json.loads((locale_path / "en_US.json").read_text(encoding="utf-8"))
    brazilian = json.loads((locale_path / "pt_BR.json").read_text(encoding="utf-8"))
    assert set(brazilian) - set(english) == {
        "lang.pt_BR", "data_viewer.more_actions",
        "table_designer.more_field_actions", "sql_editor.more_tools",
        "sql_editor.cursor_location", "sql_editor.cursor_location_tip",
    }
    from string import Formatter

    for key, value in brazilian.items():
        assert isinstance(value, str) and value.strip(), key
        if key in english:
            source_vars = {name for _, name, _, _ in Formatter().parse(english[key]) if name}
            translated_vars = {name for _, name, _, _ in Formatter().parse(value) if name}
            assert source_vars == translated_vars, key
    try:
        set_language("pt_BR")
        assert t("menu.file") == "&Arquivo"
        assert t("toolbar.connection") == "Conexão"
        assert t("connection.password") == "Senha"
        # Untranslated messages remain readable in English, not raw key names.
        missing = next(k for k in english if k not in brazilian)
        assert t(missing) == english[missing]
    finally:
        set_language("en_US")
