"""Демонстрационный отчёт: использует все классы rst_report.

Запуск::

    pip install sphinx sphinx-design
    python examples/demo.py
    cd examples/sphinx
    sphinx-build -b html . _build/html
"""

from __future__ import annotations

import base64
import os

from rst_report import (
    Bold,
    BulletList,
    Caution,
    Danger,
    DefinitionList,
    Directive,
    Document,
    EnumeratedList,
    Error,
    FieldList,
    Figure,
    Hint,
    Image,
    Important,
    Italic,
    Label,
    ListTable,
    Literal,
    Math,
    Note,
    Num,
    Paragraph,
    Ref,
    Role,
    RoleDef,
    Rubric,
    Section,
    SeeAlso,
    Text,
    Tip,
    Todo,
    Warning,
)


#: 1x1 прозрачный PNG — заглушка, чтобы Sphinx не ругался на картинку.
_PLACEHOLDER_PNG = (
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk"
    "YAAAAAYAAjCB0C8AAAAASUVORK5CYII="
)


def build_document() -> Document:
    doc = Document(
        title="rst-report — демонстрация возможностей",
        prolog=[
            RoleDef("num-pos"),
            RoleDef("num-neg"),
            RoleDef("num-zero"),
        ],
    )

    # ===== 1. Инлайн-элементы =============================================
    sec_inline = Section("Инлайн-элементы", level=1, label="inline")
    sec_inline.add(
        Paragraph(
            "Обычный текст, ", Bold("жирный"), ", ", Italic("курсив"),
            ", ", Literal("моноширинный"), ", формула ", Math("E = mc^2"),
            ", ссылка ", Ref("tables", "к таблицам"), ".",
        ),
        Paragraph(
            "Роль с цветом: ", Role("num-pos", "+12.34"), " и ",
            Role("num-neg", "-5.67"), ".",
        ),
    )

    # ===== 2. Заголовки, метки, рубрики ==================================
    sec_head = Section("Секции и рубрики", level=1, label="heads")
    sec_head.add(
        Paragraph("Ниже — подсекция второго уровня."),
        Section("Подсекция", Paragraph("Текст второй секции."), level=2),
        Rubric("Произвольная рубрика"),
        Paragraph("Текст под рубрикой."),
        Label("extra-label"),
        Paragraph("Метка extra-label установлена."),
    )

    # ===== 3. Списки =====================================================
    sec_lists = Section("Списки", level=1, label="lists")
    sec_lists.add(
        Paragraph("Маркированный:"),
        BulletList(Text("первый"), Text("второй"), Text("третий")),
        Paragraph("Нумерованный:"),
        EnumeratedList(Text("раз"), Text("два"), Text("три")),
        Paragraph("Список полей:"),
        FieldList(
            ("Цена", Num(1234.5, "{:,.2f}")),
            ("Прибыль", Num(120.0, "{:+,.2f}", color=True)),
            ("Убыток", Num(-80.0, "{:+,.2f}", color=True)),
            ("Ноль", Num(0.0, "{:+.2f}", color=True)),
        ),
        Paragraph("Список определений:"),
        DefinitionList(
            ("Акция", Paragraph("Доля в капитале компании.")),
            ("Облигация", "Долговое обязательство."),
        ),
    )

    # ===== 4. Admonition-ы (все виды) ====================================
    sec_adm = Section("Admonition-ы", level=1, label="admonitions")
    sec_adm.add(
        Note("Обычная заметка."),
        Tip("Полезный совет."),
        Important("Важная информация."),
        Warning("Предупреждение."),
        Caution("Осторожно."),
        Danger("Опасно."),
        Error("Ошибка."),
        Hint("Подсказка."),
        SeeAlso("См. также."),
        Todo("Дописать раздел."),
    )

    # ===== 5. Таблицы ====================================================
    sec_tables = Section("Таблицы", level=1, label="tables")
    lt = ListTable(
        header=["Актив", "Вес", "Объем", "Баланс"],
        widths="auto",
        align="center",
        title="Портфель (демо)",
    )
    for ticker, w, v, b in [
        ("GOLD", 40.0, 1_000_000.0, 120_000.0),
        ("SBER", 10.0, 250_000.0, -15_000.0),
        ("CASH", 10.0, 250_000.0, 0.0),
    ]:
        lt.row(
            ticker,
            Num(w, "{:.2f} %"),
            Num(v, "{:,.2f} руб"),
            Num(b, "{:+,.2f} руб", color=True),
        )
    sec_tables.add(lt)

    # ===== 6. Изображения и рисунки =====================================
    sec_fig = Section("Изображения", level=1, label="figures")
    sec_fig.add(
        Paragraph("Изображение без подписи:"),
        Image("gallery/sample.png", alt="sample", scale=80),
        Paragraph("Рисунок с подписью:"),
        Figure(
            "gallery/sample.png",
            caption="Пример рисунка",
            alt="sample",
            align="center",
            scale=80,
        ),
    )

    # ===== 7. Произвольные директивы (sphinx-design) ====================
    sec_grid = Section("Карточки (sphinx-design)", level=1, label="grid")
    sec_grid.add(
        Paragraph(
            "Директивы расширений подключаются через универсальный ",
            Literal("Directive"), ". Пример для ", Literal("sphinx-design"),
            " (требует установки расширения в ", Literal("conf.py"),
            ").",
        ),
        Directive(
            "grid",
            *[
                Directive(
                    "grid-item-card",
                    Paragraph(t),
                    options={"text-align": "center"},
                )
                for t in ("Активы", "Резерв", "Собственные средства")
            ],
            # options={"class": "sd-container"},
        ),
    )

    # ===== 8. Вложенность ===============================================
    sec_nest = Section("Вложенность", level=1, label="nest")
    inner = Section("Внутри секции", level=2)
    inner.add(Directive("note", Paragraph("Заметка внутри секции.")))
    sec_nest.add(
        Paragraph("Демонстрация отступов при вложенности:"),
        inner,
    )

    doc.add(
        sec_inline, sec_head, sec_lists, sec_adm,
        sec_tables, sec_fig, sec_grid, sec_nest,
    )
    return doc


def ensure_placeholder(out_dir: str) -> None:
    gallery = os.path.join(out_dir, "gallery")
    os.makedirs(gallery, exist_ok=True)
    path = os.path.join(gallery, "sample.png")
    if not os.path.exists(path):
        with open(path, "wb") as f:
            f.write(base64.b64decode(_PLACEHOLDER_PNG))


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(here, "sphinx")

    ensure_placeholder(out_dir)

    doc = build_document()
    out_path = os.path.join(out_dir, "index.rst")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(doc.render())

    print(f"Записано: {out_path}")
    print(f"Сборка:   cd {out_dir} && sphinx-build -b html . _build/html")


if __name__ == "__main__":
    main()