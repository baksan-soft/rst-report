"""rst-report — генератор отчётов в формате reStructuredText для Sphinx."""

from .core import Node, Container, Document, INDENT, pad, directive_header
from .inline import Inline, Text, Bold, Italic, Literal, Role, Ref, Math
from .blocks import (
    Paragraph, Section, Directive, RoleDef, Label, Rubric, Todo,
    Note, Warning, Tip, Important, Caution, Danger, Attention, Error, Hint, SeeAlso,
)
from .lists import BulletList, EnumeratedList, FieldList, DefinitionList
from .tables import ListTable
from .figures import Image, Figure
from .numbers import Num

__all__ = [
    # core
    "Node", "Container", "Document", "INDENT", "pad", "directive_header",
    # inline
    "Inline", "Text", "Bold", "Italic", "Literal", "Role", "Ref", "Math",
    # blocks
    "Paragraph", "Section", "Directive", "RoleDef", "Label", "Rubric", "Todo",
    "Note", "Warning", "Tip", "Important", "Caution", "Danger",
    "Attention", "Error", "Hint", "SeeAlso",
    # lists
    "BulletList", "EnumeratedList", "FieldList", "DefinitionList",
    # tables
    "ListTable",
    # figures
    "Image", "Figure",
    # numbers
    "Num",
]

__version__ = "0.1.0"