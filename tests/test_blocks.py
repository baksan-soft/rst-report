from rst_report import (
    Directive, Label, Note, Paragraph, Section, Todo, Warning,
)


def test_section_label_and_underline():
    s = Section("Портфель", level=1, label="pf")
    out = s.render()
    assert out.startswith(".. _pf:")
    assert "Портфель\n#########" in out


def test_section_levels():
    for lvl, ch in Section._CHARS.items():
        s = Section("X", level=lvl)
        assert f"X\n{ch * 3}" in s.render()


def test_section_nested_paragraph():
    s = Section("Title", level=1)
    s.add(Paragraph("hello ", "world"))
    out = s.render()
    assert "hello world" in out


def test_directive_with_options_and_body():
    d = Directive(
        "figure",
        Paragraph("caption"),
        arguments=["img.png"],
        options={"align": "center", "scale": "80%"},
    )
    out = d.render()
    assert ".. figure:: img.png" in out
    assert "   :align: center" in out
    assert "   :scale: 80%" in out
    assert "    caption" in out


def test_note_and_warning():
    assert Note("x").render().startswith(".. note::")
    assert Warning("x").render().startswith(".. warning::")


def test_label():
    assert Label("abc").render() == ".. _abc:"


def test_todo():
    assert Todo("fix").render().startswith(".. todo::")