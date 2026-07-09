"""Sphinx configuration for the public documentation skeleton."""

project = "Cloud-Native 5G RAN Intelligence Platform"
author = "Aravind Anchala"
project_copyright = "2026, Aravind Anchala"

extensions: list[str] = []
templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

html_theme = "alabaster"
