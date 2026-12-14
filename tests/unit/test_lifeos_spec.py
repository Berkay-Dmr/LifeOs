from __future__ import annotations

import ast
from pathlib import Path


def test_pyinstaller_data_sources_exist():
    project_root = Path(__file__).resolve().parents[2]
    spec = ast.parse((project_root / "lifeos.spec").read_text(encoding="utf-8"))
    analysis = next(
        node
        for node in ast.walk(spec)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "Analysis"
    )
    datas = next(keyword.value for keyword in analysis.keywords if keyword.arg == "datas")

    for source, _destination in ast.literal_eval(datas):
        assert (project_root / source).exists(), source
