"""Publish the repository's authoritative thesis PDF with every MkDocs build."""
from pathlib import Path
from shutil import copy2

from mkdocs.exceptions import PluginError


def on_pre_build(config):
    source = Path(config.config_file_path).resolve().parent / "main.pdf"
    if not source.is_file():
        raise PluginError("Missing thesis: add main.pdf to the repository root before building.")
    with source.open("rb") as handle:
        if handle.read(5) != b"%PDF-":
            raise PluginError("main.pdf is not a PDF file. Check that it is not a Git LFS pointer.")
    destination = Path(config.docs_dir) / "assets" / "thesis.pdf"
    destination.parent.mkdir(parents=True, exist_ok=True)
    copy2(source, destination)
