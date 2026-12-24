from checker import Check, get_alert


def test_alert_when_site_goes_down():
    assert get_alert(was_up=True, is_up=False) == "ALERT"


def test_no_repeat_alert_when_still_down():
    assert get_alert(was_up=False, is_up=False) is None


def test_fixed_when_site_comes_back():
    assert get_alert(was_up=False, is_up=True) == "FIXED"


def test_no_alert_when_still_up():
    assert get_alert(was_up=True, is_up=True) is None


def test_check_is_up():
    check = Check("Example", "UP", 200, 0.2)
    assert check.is_up()