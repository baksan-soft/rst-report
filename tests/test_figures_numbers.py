from rst_report import Figure, Image, Num


def test_image():
    out = Image("p.png", alt="pic", scale=80).render()
    assert ".. image:: p.png" in out
    assert "   :alt: pic" in out
    assert "   :scale: 80%" in out


def test_figure_with_caption():
    out = Figure("p.png", caption="Cap", align="center").render()
    assert ".. figure:: p.png" in out
    assert "Cap" in out


def test_num_plain():
    assert Num(1.234, "{:.2f}").render() == "1.23"


def test_num_color():
    assert Num(1.5, "{:+.2f}", color=True).render() == ":num-pos:`+1.50`"
    assert Num(-1.5, "{:+.2f}", color=True).render() == ":num-neg:`-1.50`"
    assert Num(0, "{:+.2f}", color=True).render() == ":num-zero:`+0.00`"


def test_num_bold_italic():
    assert Num(1, "{:.0f}", bold=True).render() == "**1**"
    assert Num(1, "{:.0f}", italic=True).render() == "*1*"