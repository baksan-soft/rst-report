# rst-report

Генератор отчётов в формате reStructuredText для Sphinx (HTML-билд).
Небольшая библиотека классов для программной сборки RST-документов:
секции, параграфы, списки, таблицы, рисунки, admonition-ы, числа с
цветовым выделением.

## Установка

Пока пакет не опубликован на PyPI, установка — из GitHub:

```bash
pip install "git+https://github.com/baksan-soft/rst-report.git"
```

Можно закрепить версию:

```bash
pip install "git+https://github.com/baksan-soft/rst-report.git@v0.1.0"
```

### Для разработки

```bash
git clone https://github.com/baksan-soft/rst-report.git
cd rst-report
pip install -e ".[dev]"
pytest -q
```

## Быстрый старт

```python
from rst_report import Document, Section, Paragraph, Num

doc = Document(title="Отчёт")
doc.add(Section(
    "Итоги",
    Paragraph("Прибыль: ", Num(12.5, "{:+.2f}", color=True)),
))
open("index.rst", "w", encoding="utf-8").write(doc.render())
```

В `conf.py` Sphinx:

```python
rst_prolog = """
.. role:: num-pos
.. role:: num-neg
.. role:: num-zero
"""
html_css_files = ["custom.css"]
```

`_static/custom.css`:

```css
.num-pos  { color: green; font-weight: bold; }
.num-neg  { color: red;   font-weight: bold; }
.num-zero { color: gray; }
```

## Демо

Полный пример, использующий все классы библиотеки:

```bash
python examples/demo.py
cd examples/sphinx
sphinx-build -b html . _build/html
# открыть examples/sphinx/_build/html/index.html
```

## Состав

- **Ядро**: `Node`, `Container`, `Document`, `pad`, `directive_header`.
- **Инлайн**: `Inline`, `Text`, `Bold`, `Italic`, `Literal`, `Role`,
  `Ref`, `Math`, `Num`.
- **Блоки**: `Section`, `Paragraph`, `Directive`, `Label`, `Rubric`,
  `Todo`, admonition-ы (`Note`, `Warning`, `Tip`, `Important`, `Caution`,
  `Danger`, `Attention`, `Error`, `Hint`, `SeeAlso`).
- **Списки**: `BulletList`, `EnumeratedList`, `FieldList`, `DefinitionList`.
- **Таблицы**: `ListTable`.
- **Изображения**: `Image`, `Figure`.

Любую директиву Sphinx, для которой нет обёртки, можно создать через
`Directive("имя", *дети, arguments=[...], options={...})` — например,
`grid`/`grid-item-card` из `sphinx-design`, `toctree`, `include` и т. п.

## Тесты

```bash
pytest -q
```

## Лицензия

MIT.