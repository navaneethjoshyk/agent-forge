"""Renders a hand-built AppSpec and checks the output is valid Python/HTML.
No network / API calls are made."""
import ast
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app_forge.spec import AppSpec
from app_forge.render import render_main_py, render_index_html, write_app


def sample_spec() -> AppSpec:
    return AppSpec(
        name="Bullet to Haiku",
        slug="bullet-to-haiku",
        description="Turns bullet points into a haiku.",
        input_label="Bullet points",
        output_label="Haiku",
        task_prompt_template="Turn the following bullet points into a haiku:\n\n{input}",
    )


def test_render_main_py_is_valid_python():
    source = render_main_py(sample_spec())
    ast.parse(source)
    assert "TASK_PROMPT_TEMPLATE" in source
    assert "/generate" in source


def test_render_index_html_has_labels():
    html = render_index_html(sample_spec())
    assert "Bullet points" in html
    assert "Haiku" in html


def test_write_app(tmp_path=Path("/tmp/app_forge_test_out")):
    tmp_path.mkdir(parents=True, exist_ok=True)
    app_dir = write_app(sample_spec(), tmp_path)
    assert (app_dir / "main.py").exists()
    assert (app_dir / "static" / "index.html").exists()
    ast.parse((app_dir / "main.py").read_text())


if __name__ == "__main__":
    test_render_main_py_is_valid_python()
    test_render_index_html_has_labels()
    test_write_app()
    print("All tests passed.")
