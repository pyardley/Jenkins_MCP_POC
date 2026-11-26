from sample_app.calculator import add


def test_add_positive():
    result = add(2, 2)
    assert result == 4, "add(2, 2) returned %s; expected the sum 4" % result
