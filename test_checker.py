from datetime import timedelta

import requests

from checker import Check, Website, get_alert


class FakeResponse:
    def __init__(self, status_code):
        self.status_code = status_code
        self.elapsed = timedelta(seconds=0.5)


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


def test_check_is_not_up():
    check = Check("Example", "DOWN")
    assert not check.is_up()


def test_website_is_up(monkeypatch):
    monkeypatch.setattr(requests, "get", lambda url, timeout: FakeResponse(200))
    check = Website("Test", "https://test.example", 60).check()
    assert check.status == "UP"
    assert check.seconds == 0.5


def test_website_is_down(monkeypatch):
    def fake_get(url, timeout):
        raise requests.exceptions.ConnectionError

    monkeypatch.setattr(requests, "get", fake_get)
    check = Website("Test", "https://test.example", 60).check()
    assert check.status == "DOWN"