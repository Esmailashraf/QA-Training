
import pytest


def test_addition():
    assert 2 + 3 == 5


def test_subtraction():
    assert 5 - 2 == 3


def test_multiplication():
    assert 2 * 3 == 6


@pytest.fixture
def username():
    return "esmail"


def test_login(username):
    password = "1234"

    assert username == "esmail" and password == "1234"


def test_valid_email():
    email = "esmail@example.com"

    assert "@" in email and "." in email
