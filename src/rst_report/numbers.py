"""Форматирование чисел с цветовым выделением через роли Sphinx.

Требуется в ``conf.py``::

    rst_prolog = '''
    .. role:: num-pos
    .. role:: num-neg
    .. role:: num-zero
    '''

и в CSS темы::

    .num-pos  { color: green; }
    .num-neg  { color: red;   }
    .num-zero { color: gray;  }
"""

from __future__ import annotations

from .inline import Inline


class Num(Inline):
    """Число с форматированием и опциональным цветом по знаку.

    :param value: число.
    :param template: формат (``"{:,.2f}"``, ``"{:+.2f}"`` …).
    :param color: красить по знаку (``+`` зелёный, ``-`` красный, ``0`` серый).
    :param bold: обернуть в ``**``.
    :param italic: обернуть в ``*``.
    """

    def __init__(
        self,
        value: float,
        template: str = "{:,.2f}",
        *,
        color: bool = False,
        bold: bool = False,
        italic: bool = False,
    ):
        self.value = value
        self.template = template
        self.color = color
        self.bold = bold
        self.italic = italic

    def render(self, level: int = 0) -> str:
        s = self.template.format(self.value)
        if self.color:
            role = (
                "num-pos" if self.value > 0
                else "num-neg" if self.value < 0
                else "num-zero"
            )
            s = f":{role}:`{s}`"
        if self.italic:
            s = f"*{s}*"
        if self.bold:
            s = f"**{s}**"
        return s