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


def _standalone_method(relative_path, class_name, method_name, namespace):
    """Exercise routing logic without starting Qt or connecting to a database."""
    module = ast.parse((ROOT / relative_path).read_text(encoding="utf-8"))
    cls = next(node for node in module.body if isinstance(node, ast.ClassDef) and node.name == class_name)
    method = next(node for node in cls.body if isinstance(node, ast.FunctionDef) and node.name == method_name)
    method.decorator_list = []
    code = compile(ast.Module(body=[method], type_ignores=[]), relative_path, "exec")
    exec(code, namespace)
    return namespace[method_name]


def test_table_document_identity_includes_connection_database_and_kind():
    from types import SimpleNamespace

    def document(kind, connection, database, table):
        properties = {"documentKind": kind, "connectionId": connection,
                      "databaseName": database, "tableName": table}
        return SimpleNamespace(property=properties.get)

    docs = [
        document("table-data", "another-connection", "sales", "users"),
        document("table-data", "conn", "another-db", "users"),
        document("table-design", "conn", "sales", "users"),
        document("table-data", "conn", "sales", "users"),
    ]
    selected = []
    workspace = SimpleNamespace(count=lambda: len(docs), widget=docs.__getitem__,
                                setCurrentIndex=selected.append)
    method = _standalone_method("main_window.py", "MainWindow", "open_table_tab",
                                {"config": {}})
    method(SimpleNamespace(_workspace=workspace), "conn", "sales", "users")
    assert selected == [3]


def test_design_toolbar_routes_existing_or_new_table_using_selected_database():
    from types import SimpleNamespace

    selected = {"type": "table", "connection_id": "server", "database": "inventory", "name": "items"}
    item = SimpleNamespace(data=lambda *_: selected)
    opened = []
    browser = SimpleNamespace(currentItem=lambda: item,
                              _design_table=lambda node: opened.append(("design", node)),
                              _new_table_in_db=lambda conn, db: opened.append(("new", conn, db)))
    window = SimpleNamespace(_object_browser=browser, _get_active_connection=lambda: "server",
                             _get_current_database=lambda: "inventory")
    qt = SimpleNamespace(ItemDataRole=SimpleNamespace(UserRole=0))
    method = _standalone_method("main_window.py", "MainWindow", "_design_table", {"Qt": qt})
    method(window)
    assert opened == [("design", item)]
    selected.update(type="database", name="inventory")
    method(window)
    assert opened[-1] == ("new", "server", "inventory")


def test_saved_connection_reload_replaces_tree_and_emits_change():
    from types import SimpleNamespace

    saved = [SimpleNamespace(group="", id="a"), SimpleNamespace(group="", id="b")]
    tree = ["stale"]
    changes = []
    browser = SimpleNamespace(
        _search_results_item=None, _catalogs={"stale": {}},
        clear=tree.clear, _create_connection_item=lambda conn, parent: tree.append(conn.id),
        _search_bar=SimpleNamespace(text=lambda: ""), _filter_connections=lambda _: None,
        connections_changed=SimpleNamespace(emit=lambda: changes.append(True)),
    )
    db = SimpleNamespace(list_connections=lambda: saved, list_favorites=lambda: [])
    method = _standalone_method("widgets/object_browser.py", "ObjectBrowser",
                                "_load_saved_connections", {"local_db": db, "ConnectionInfo": object})
    method(browser)
    method(browser)
    assert tree == ["a", "b"]
    assert len(changes) == 2
    assert not browser._catalogs
