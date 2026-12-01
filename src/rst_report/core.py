"""Ядро библиотеки: базовые узлы дерева RST-документа."""

from __future__ import annotations

from typing import Iterable, Optional

INDENT = "    "


class Node:
    """Базовый узел дерева RST-документа.

    :cvar _indents_self: True, если узел сам добавляет отступ в ``render(level)``.
        Используется контейнерами, которые оборачивают чужой ``render``
        (например, :class:`DefinitionList`).
    """

    _indents_self: bool = False

    def render(self, level: int = 0) -> str:
        raise NotImplementedError(f"{type(self).__name__} must implement render()")

    def __str__(self) -> str:
        return self.render()


class Container(Node):
    """Контейнер узлов. Склеивает детей через разделитель ``sep``."""

    _indents_self = True

    def __init__(self, *children: Node, sep: str = "\n"):
        self.children: list[Node] = []
        self.sep = sep
        self.add(*children)

    def add(self, *nodes) -> "Container":
        for n in nodes:
            if isinstance(n, (list, tuple)):
                self.children.extend(x for x in n if x is not None)
            elif n is not None:
                self.children.append(n)
        return self

    def render(self, level: int = 0) -> str:
        return self.sep.join(c.render(level) for c in self.children)

    def __len__(self) -> int:
        return len(self.children)

    def __iter__(self):
        return iter(self.children)


class Document(Container):
    """Корневой документ."""

    def __init__(
        self,
        *children: Node,
        title: Optional[str] = None,
        prolog: Iterable[Node] = (),
        sep: str = "\n\n",
    ):
        super().__init__(*children, sep=sep)
        self.title = title
        self.prolog = list(prolog)

    def render(self, level: int = 0) -> str:
        parts: list[str] = []
        if self.title:
            parts.append(f".. title:: {self.title}")
        for p in self.prolog:
            parts.append(p.render(level))
        body = super().render(level)
        if body:
            parts.append(body)
        return "\n\n".join(parts).rstrip() + "\n"


def pad(level: int) -> str:
    """Строка отступа для заданного уровня вложенности."""
    return INDENT * level


def directive_header(
    name: str,
    arguments: Optional[list[str]] = None,
    options: Optional[dict[str, str]] = None,
    level: int = 0,
) -> list[str]:
    """Собрать строки шапки директивы: ``.. name:: args`` + опции."""
    p = pad(level)
    header = f"{p}.. {name}::"
    if arguments:
        header += " " + " ".join(arguments)
    lines = [header]
    for k, v in (options or {}).items():
        lines.append(f"{p}   :{k}: {v}")
    return lines