"""Изображения и рисунки."""

from __future__ import annotations

from typing import Optional, Union

from .blocks import Directive
from .core import Node, directive_header, pad


class Image(Directive):
    """Директива ``.. image::``."""

    def __init__(
        self,
        path: str,
        *,
        alt: Optional[str] = None,
        align: str = "center",
        scale: Optional[int] = None,
        width: Optional[str] = None,
        height: Optional[str] = None,
        target: Optional[str] = None,
    ):
        opts = {"align": align}
        if alt: opts["alt"] = alt
        if scale is not None: opts["scale"] = f"{scale}%"
        if width: opts["width"] = width
        if height: opts["height"] = height
        if target: opts["target"] = target
        super().__init__("image", arguments=[path], options=opts)


class Figure(Directive):
    """Директива ``.. figure::`` с подписью.

    Подпись рендерится с отступом 3 пробела (требование docutils:
    «Figure caption must be a paragraph or empty comment»).
    """

    def __init__(
        self,
        path: str,
        caption: Union[Node, str] = "",
        *,
        alt: Optional[str] = None,
        align: str = "center",
        scale: Optional[int] = None,
        name: Optional[str] = None,
    ):
        opts = {"align": align}
        if alt: opts["alt"] = alt
        if scale is not None: opts["scale"] = f"{scale}%"
        if name: opts["name"] = name
        super().__init__("figure", arguments=[path], options=opts)
        self.caption = caption

    def render(self, level: int = 0) -> str:
        lines = directive_header(
            "figure", self.arguments, self.options, level
        )
        if self.caption:
            cap = (
                self.caption.render(level)
                if isinstance(self.caption, Node)
                else self.caption
            )
            lines.append("")
            lines.append(f"{pad(level)}   {cap}")
        return "\n".join(lines) + "\n"