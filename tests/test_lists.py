from rst_report import (
    BulletList, DefinitionList, EnumeratedList, FieldList, Paragraph, Text,
)


def test_bullet_list():
    bl = BulletList(Text("a"), Text("b"))
    assert bl.render() == "- a\n- b\n"


def test_enumerated_list():
    el = EnumeratedList(Text("a"), Text("b"))
    assert el.render() == "1. a\n2. b\n"


def test_field_list():
    fl = FieldList(("A", "1"), ("B", Text("2")))
    assert fl.render() == ":A: 1\n:B: 2\n"


def test_definition_list_text_body():
    dl = DefinitionList(("Term", Text("body")))
    assert "Term:\n    body" in dl.render()


def test_definition_list_string_body():
    dl = DefinitionList(("Term", "body"))
    assert "Term:\n    body" in dl.render()


def test_definition_list_paragraph_body():
    dl = DefinitionList(("Term", Paragraph("body")))
    out = dl.render()
    assert "Term:\n    body" in out
    # отступ не должен удвоиться
    assert "Term:\n        body" not in out