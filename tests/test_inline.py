from rst_report import Bold, Italic, Literal, Math, Ref, Role


def test_bold_italic():
    assert Bold("x").render() == "**x**"
    assert Italic("x").render() == "*x*"


def test_literal_math():
    assert Literal("x").render() == "``x``"
    assert Math("a^2 + b^2").render() == ":math:`a^2 + b^2`"


def test_ref():
    assert Ref("target").render() == ":ref:`target`"
    assert Ref("target", "Title").render() == ":ref:`Title <target>`"


def test_role():
    assert Role("num-pos", "+1.23").render() == ":num-pos:`+1.23`"