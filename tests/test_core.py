from rst_report import Container, Document, Text, pad


def test_pad():
    assert pad(0) == ""
    assert pad(2) == "        "


def test_container_joins_with_sep():
    c = Container(Text("a"), Text("b"), sep="\n")
    assert c.render() == "a\nb"


def test_container_add_flattens_lists():
    c = Container()
    c.add([Text("a"), Text("b")], Text("c"))
    assert [n.render() for n in c] == ["a", "b", "c"]


def test_document_with_title_and_prolog():
    doc = Document(
        Text("body"),
        title="My Report",
        prolog=[Text(".. role:: x")],
    )
    out = doc.render()
    assert ".. title:: My Report" in out
    assert ".. role:: x" in out
    assert "body" in out
    assert out.endswith("\n")