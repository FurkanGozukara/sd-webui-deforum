import importlib
import importlib.metadata
import sys
from pathlib import Path


REPO_DIR = Path(__file__).resolve().parents[1]
WEBUI_DIR = REPO_DIR.parents[1]

for path in (
    WEBUI_DIR,
    REPO_DIR,
    REPO_DIR / "scripts",
    REPO_DIR / "scripts" / "deforum_helpers" / "src",
):
    sys.path.insert(0, str(path))


def require_distribution(distribution_name):
    version = importlib.metadata.version(distribution_name)
    print(f"OK package {distribution_name}=={version}")


def require_import(module_name):
    importlib.import_module(module_name)
    print(f"OK import {module_name}")


def require_file(relative_path):
    path = REPO_DIR / relative_path
    if not path.is_file():
        raise FileNotFoundError(path)
    print(f"OK file {relative_path}")
    return path


def verify_webui_entrypoint():
    script_path = require_file("scripts/deforum.py")
    text = script_path.read_text(encoding="utf-8")
    required_snippets = (
        "script_callbacks.on_ui_tabs(on_ui_tabs)",
        "script_callbacks.on_ui_settings(on_ui_settings)",
        "init_deforum()",
    )
    for snippet in required_snippets:
        if snippet not in text:
            raise AssertionError(f"Missing WebUI entrypoint snippet in scripts/deforum.py: {snippet}")

    ui_path = require_file("scripts/deforum_helpers/ui_right.py")
    ui_text = ui_path.read_text(encoding="utf-8")
    if 'return [(deforum_interface, "Deforum", "deforum_interface")]' not in ui_text:
        raise AssertionError("Deforum tab return tuple was not found in ui_right.py")
    print("OK WebUI Deforum tab entrypoint")


def main():
    print(f"python: {sys.executable}")
    print(f"repo: {REPO_DIR}")
    print(f"webui: {WEBUI_DIR}")

    for distribution_name in (
        "numexpr",
        "matplotlib",
        "pandas",
        "av",
        "pims",
        "imageio-ffmpeg",
        "rich",
        "gdown",
    ):
        require_distribution(distribution_name)

    for module_name in (
        "numexpr",
        "matplotlib",
        "pandas",
        "av",
        "pims",
        "imageio_ffmpeg",
        "gdown",
        "scripts.deforum_extend_paths",
        "scripts.deforum_api_models",
    ):
        require_import(module_name)

    verify_webui_entrypoint()
    print("Deforum WebUI extension verification passed")


if __name__ == "__main__":
    main()
