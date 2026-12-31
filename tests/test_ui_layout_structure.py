"""Compile and smoke-check structural contracts of the UI refactor.

This is a fast, headless check. Visual behavior must also be checked on Windows.
"""

import ast
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1] / "open_navicat" / "ui"


def _class_methods(relative_path: str, class_name: str) -> set[str]:
    source = (ROOT / relative_path).read_text(encoding="utf-8")
    module = ast.parse(source, filename=relative_path)
    for node in module.body:
        if isinstance(node, ast.ClassDef) and node.name == class_name:
            return {
                method.name for method in node.body
                if isinstance(method, (ast.FunctionDef, ast.AsyncFunctionDef))
            }
    raise AssertionError(f"{class_name} not found in {relative_path}")


def test_main_window_navigation_and_layout_contracts():
    methods = _class_methods("main_window.py", "MainWindow")
    assert {"_save_workspace_splitter", "_update_workspace_status",
            "_update_information_pane", "_toggle_info_pane",
            "_toggle_nav_pane", "_toggle_focus_mode",
            "_create_toolbar", "_setup_menubar"} <= methods


def test_sql_editor_has_splitter_and_cursor_contracts():
    methods = _class_methods("widgets/sql_editor.py", "SQLEditorWidget")
    assert {"_remember_result_splitter", "_update_cursor_location",
            "_editor_clear", "_execute", "_save_query"} <= methods


def test_table_designer_and_object_browser_navigation_contracts():
    designer = _class_methods("widgets/table_designer.py", "TableDesignerWidget")
    browser = _class_methods("widgets/object_browser.py", "ObjectBrowser")
    assert {"_show_sql_preview", "_update_preview", "_save"} <= designer
    assert {"_focus_connection_filter", "_refresh_selected"} <= browser
