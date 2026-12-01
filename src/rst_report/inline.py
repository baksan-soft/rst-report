"""Инлайн-элементы: текст, выделение, ссылки, роли, математика."""

from __future__ import annotations

from typing import Optional, Union

from .core import Node


class Inline(Node):
    """Базовый класс для инлайн-элементов (не создают блок)."""


class Text(Inline):
    """Простой текст."""

    def __init__(self, text: str):
        self.text = text

    def render(self, level: int = 0) -> str:
        return self.text


def _wrap(children: tuple[Union[Node, str], ...]) -> list[Node]:
    return [Text(c) if isinstance(c, str) else c for c in children]


class Bold(Inline):
    """Жирный текст: ``**...**``."""

    def __init__(self, *children: Union[Node, str]):
        self.children = _wrap(children)

    def render(self, level: int = 0) -> str:
        return f"**{''.join(c.render(level) for c in self.children)}**"


class Italic(Inline):
    """Курсив: ``*...*``."""

    def __init__(self, *children: Union[Node, str]):
        self.children = _wrap(children)

    def render(self, level: int = 0) -> str:
        return f"*{''.join(c.render(level) for c in self.children)}*"


class Literal(Inline):
    """Моноширинный текст: ``...``."""

    def __init__(self, text: str):
        self.text = text

    def render(self, level: int = 0) -> str:
        return f"``{self.text}``"


class Role(Inline):
    """Произвольная роль: ``:name:`content```."""

    def __init__(self, name: str, content: Union[Node, str]):
        self.name = name
        self.content = Text(content) if isinstance(content, str) else content

    def render(self, level: int = 0) -> str:
        return f":{self.name}:`{self.content.render(level)}`"


class Ref(Inline):
    """Ссылка на метку: ``:ref:`title <target>```."""

    def __init__(self, target: str, title: Optional[str] = None):
        self.target = target
        self.title = title

    def render(self, level: int = 0) -> str:
        if self.title:
            return f":ref:`{self.title} <{self.target}>`"
        return f":ref:`{self.target}`"


class Math(Inline):
    """Инлайн-формула: ``:math:`...```."""

    def __init__(self, expr: str):
        self.expr = expr

    def render(self, level: int = 0) -> str:
        return f":math:`{self.expr}`"