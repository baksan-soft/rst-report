"""Блочные элементы: секции, параграфы, директивы, admonition-ы."""

from __future__ import annotations

from typing import Optional, Union

from .core import Node, Container, directive_header, pad
from .inline import Text


class Paragraph(Container):
    """Параграф: склеивает инлайн-элементы без разделителя."""

    def __init__(self, *children: Union[Node, str], sep: str = ""):
        super().__init__(
            *[Text(c) if isinstance(c, str) else c for c in children],
            sep=sep,
        )

    def render(self, level: int = 0) -> str:
        return pad(level) + super().render(level)


class Section(Container):
    """Заголовок секции с подчёркиванием.

    :param title: текст заголовка.
    :param level: уровень (1..5) — определяет символ подчёркивания.
    :param label: имя метки (``.. _label:``) перед заголовком.
    """

    _CHARS = {1: "#", 2: "*", 3: "=", 4: "-", 5: "~"}

    def __init__(
        self,
        title: str,
        *children: Node,
        level: int = 1,
        label: Optional[str] = None,
        sep: str = "\n\n",
    ):
        super().__init__(*children, sep=sep)
        self.title = title
        self.level = level
        self.label = label

    def render(self, level: int = 0) -> str:
        parts: list[str] = []
        if self.label:
            parts.append(f"{pad(level)}.. _{self.label}:")
        ch = self._CHARS.get(self.level, "#")
        underline = ch * (len(self.title) + 2)
        parts.append(f"{pad(level)}{self.title}\n{pad(level)}{underline}")
        body = Container.render(self, level)
        if body:
            parts.append(body)
        return "\n\n".join(parts)


class Directive(Container):
    """Универсальная директива RST.

    Строковые дочерние элементы автоматически оборачиваются в :class:`Paragraph`,
    чтобы у содержимого директивы был корректный отступ.

    :param name: имя директивы (``note``, ``figure``, ``grid-item-card`` …).
    :param arguments: позиционные аргументы (например, путь к картинке).
    :param options: словарь опций (``:alt:``, ``:align:`` …).
    """

    def __init__(
        self,
        name: str,
        *children: Node,
        arguments: Optional[list[str]] = None,
        options: Optional[dict[str, str]] = None,
        sep: str = "\n",
    ):
        wrapped = [Paragraph(c) if isinstance(c, str) else c for c in children]
        super().__init__(*wrapped, sep=sep)
        self.name = name
        self.arguments = arguments or []
        self.options = options or {}

    def render(self, level: int = 0) -> str:
        lines = directive_header(self.name, self.arguments, self.options, level)
        if self.children:
            lines.append("")
            for c in self.children:
                lines.append(c.render(level + 1))
        return "\n".join(lines) + "\n"


class RoleDef(Directive):
    """Определение роли: ``.. role:: name`` (с необязательными опциями)."""

    def __init__(self, name: str, **options: str):
        super().__init__("role", arguments=[name], options=options)


class _Admonition(Directive):
    _NAME = "admonition"

    def __init__(self, *children: Union[Node, str], title: Optional[str] = None):
        super().__init__(self._NAME, *children, arguments=[title] if title else None)


class Note(_Admonition):
    _NAME = "note"


class Warning(_Admonition):
    _NAME = "warning"


class Tip(_Admonition):
    _NAME = "tip"


class Important(_Admonition):
    _NAME = "important"


class Caution(_Admonition):
    _NAME = "caution"


class Danger(_Admonition):
    _NAME = "danger"


class Attention(_Admonition):
    _NAME = "attention"


class Error(_Admonition):
    _NAME = "error"


class Hint(_Admonition):
    _NAME = "hint"


class SeeAlso(_Admonition):
    _NAME = "seealso"


class Todo(Directive):
    """Директива ``.. todo::`` (из ``sphinx.ext.todo``)."""

    def __init__(self, *children: Union[Node, str]):
        super().__init__("todo", *children)


class Rubric(Directive):
    """Рубрика: ``.. rubric:: title``."""

    def __init__(self, title: str):
        super().__init__("rubric", arguments=[title])


class Label(Node):
    """Метка ``.. _name:``."""

    _indents_self = True

    def __init__(self, name: str):
        self.name = name

    def render(self, level: int = 0) -> str:
        return f"{pad(level)}.. _{self.name}:"