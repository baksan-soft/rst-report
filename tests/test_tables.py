from rst_report import ListTable, Text


def test_list_table_basic():
    t = ListTable(header=["A", "B"]).row("1", "2").row("3", "4")
    out = t.render()
    assert ".. list-table::" in out
    assert "   :header-rows: 1" in out
    assert "   * - A" in out
    assert "     - B" in out
    assert "   * - 1" in out


def test_list_table_accepts_nodes():
    t = ListTable(header=["A"]).row(Text("**x**"))
    assert "**x**" in t.render()


def test_list_table_wrong_cell_count():
    t = ListTable(header=["A", "B"])
    try:
        t.row("1")
    except ValueError as e:
        assert "2" in str(e)
    else:
        raise AssertionError("ожидали ValueError")