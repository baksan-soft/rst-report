"""Списки: маркированные, нумерованные, field-list, definition-list."""

from __future__ import annotations

from typing import Union

from .core import Node, Container, pad
from .inline import Text


class BulletList(Container):
    """Маркированный список."""

    def render(self, level: int = 0) -> str:
        p = pad(level)
        out = []
        for c in self.children:
            txt = c.render(level + 1).lstrip()
            out.append(f"{p}- {txt}")
        return "\n".join(out) + "\n"


class EnumeratedList(Container):
    """Нумерованный список."""

    def render(self, level: int = 0) -> str:
        p = pad(level)
        out = []
        for i, c in enumerate(self.children, start=1):
            txt = c.render(level + 1).lstrip()
            out.append(f"{p}{i}. {txt}")
        return "\n".join(out) + "\n"


class FieldList(Node):
    """Список полей: ``:Имя: значение``."""

    _indents_self = True

    def __init__(self, *items: tuple[str, Union[Node, str]]):
        self.items = items

    def render(self, level: int = 0) -> str:
        p = pad(level)
        lines = []
        for name, value in self.items:
            v = value.render(level) if isinstance(value, Node) else value
            lines.append(f"{p}:{name}: {v}")
        return "\n".join(lines) + "\n"


class DefinitionList(Node):
    """Список определений: термин + отступный блок.

    Тело может быть строкой или узлом. Строка оборачивается в :class:`Paragraph`.
    Если тело — инлайн-узел (например, :class:`Text`), отступ добавляется здесь;
    если блочный (``_indents_self == True``) — он ставит отступ сам.
    """

    _indents_self = True

    def __init__(self, *items: tuple[str, Union[Node, str]]):
        # импорт внутри, чтобы не было циклической зависимости lists <-> blocks
        from .blocks import Paragraph
        self.items = [
            (term, Paragraph(body) if isinstance(body, str) else body)
            for term, body in items
        ]

    def render(self, level: int = 0) -> str:
        p = pad(level)
        p_body = pad(level + 1)
        lines: list[str] = []
        for term, body in self.items:
            lines.append(f"{p}{term}:")
            rendered = body.render(level + 1)
            if getattr(body, "_indents_self", False):
                lines.append(rendered)
            else:
                for ln in rendered.splitlines():
                    lines.append(f"{p_body}{ln}" if ln else "")
        return "\n".join(lines) + "\n"