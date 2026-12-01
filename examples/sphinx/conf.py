"""Конфигурация Sphinx для демонстрации rst-report."""

project = "rst-report demo"
author = "rst-report"
release = "0.1.0"

extensions = [
    "sphinx_design",   # для .. grid:: / .. grid-item-card::
    "sphinx.ext.todo",
]

todo_include_todos = True

html_theme = "alabaster"
html_static_path = ["_static"]
html_css_files = ["custom.css"]

rst_prolog = """
.. role:: num-pos
.. role:: num-neg
.. role:: num-zero
"""