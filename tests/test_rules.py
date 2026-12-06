from app.rules import is_open


def test_is_open_during_opening_hours():
    assert is_open(10) is True


def test_is_open_at_opening_time():
    assert is_open(8) is True


def test_is_closed_at_closing_time():
    assert is_open(18) is False


def test_is_closed_outside_normal_hours():
    assert is_open(25) is False