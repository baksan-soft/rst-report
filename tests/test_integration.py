from rst_report import (
    Directive, Document, FieldList, Figure, ListTable, Note, Num,
    Paragraph, Ref, RoleDef, Section,
)


def test_full_page_renders():
    doc = Document(
        title="demo",
        prolog=[RoleDef("num-pos")],
    )
    sec = Section("Demo", level=1, label="demo")
    sec.add(Paragraph("Hello, ", Ref("demo", "world"), "."))
    sec.add(FieldList(("A", Num(1.5, "{:.2f}")),
                      ("B", Num(-2, "{:+.2f}", color=True))))
    sec.add(
        ListTable(header=["X", "Y"]).row("1", "2"),
        Figure("img.png", caption="fig", align="center"),
        Note("remember me"),
    )
    doc.add(sec)
    out = doc.render()
    assert ".. title:: demo" in out
    assert ".. role:: num-pos" in out
    assert ".. _demo:" in out
    assert ":num-neg:`-2.00`" in out
    assert ".. list-table::" in out
    assert ".. figure:: img.png" in out
    assert ".. note::" in out
    # содержимое директив — с отступом
    assert "\n    remember me" in out
    assert out.endswith("\n")