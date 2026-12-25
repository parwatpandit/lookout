from security import check_password, hash_password


def test_correct_password():
    hashed = hash_password("spiderman")
    assert check_password("spiderman", hashed)


def test_wrong_password():
    hashed = hash_password("spiderman")
    assert not check_password("batman", hashed)


def test_password_is_not_stored():
    assert "spiderman" not in hash_password("spiderman")