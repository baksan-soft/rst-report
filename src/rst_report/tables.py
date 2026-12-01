"""Таблицы: list-table."""

from __future__ import annotations

from typing import Optional, Union

from .core import Node, directive_header, pad


def _cell(x: Union[Node, str], level: int) -> str:
    return x.render(level) if isinstance(x, Node) else x


class ListTable(Node):
    """Директива ``.. list-table::``.

    :param header: список заголовков (или ``None``).
    :param widths: значение опции ``:widths:``.
    :param align: ``left``/``center``/``right``.
    :param header_rows: число строк-заголовков.
    :param stub_columns: число колонок-заголовков.
    :param title: заголовок таблицы (аргумент директивы).
    """
    _indents_self = True
    
    def __init__(
        self,
        header: Optional[list[str]] = None,
        *,
        widths: str = "auto",
        align: str = "center",
        header_rows: Optional[int] = None,
        stub_columns: int = 0,
        title: Optional[str] = None,
    ):
        self.header = list(header) if header else None
        self.rows: list[list[Union[Node, str]]] = []
        self.widths = widths
        self.align = align
        self.stub_columns = stub_columns
        self.title = title
        self.header_rows = (
            header_rows if header_rows is not None
            else (1 if header else 0)
        )

    def row(self, *cells: Union[Node, str]) -> "ListTable":
        if self.header and len(cells) != len(self.header):
            raise ValueError(
                f"Ожидалось {len(self.header)} ячеек, получено {len(cells)}"
            )
        self.rows.append(list(cells))
        return self

    def render(self, level: int = 0) -> str:
        p = pad(level)
        lines = directive_header(
            "list-table",
            arguments=[self.title] if self.title else None,
            options={
                "widths": self.widths,
                "align": self.align,
                "header-rows": str(self.header_rows),
                "stub-columns": str(self.stub_columns),
            },
            level=level,
        )
        lines.append("")
        if self.header:
            lines.append(f"{p}   * - {_cell(self.header[0], level + 1)}")
            for h in self.header[1:]:
                lines.append(f"{p}     - {_cell(h, level + 1)}")
        for r in self.rows:
            lines.append(f"{p}   * - {_cell(r[0], level + 1)}")
            for c in r[1:]:
                lines.append(f"{p}     - {_cell(c, level + 1)}")
        return "\n".join(lines) + "\n"