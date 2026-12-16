import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("person@example.com", True),
        ("person.test.com", False),
        ("person@test.com", False),
        ("person@sub.test.com", True),
        ("@example.com", True),
        ("", False),
    ],
)
def test_is_valid_email(email, expected):
    assert is_valid_email(email) is expected


@pytest.mark.parametrize(
    ("password", "expected"),
    [
        ("short1", "weak"),
        ("abcdefgh", "medium"),
        ("12345678", "medium"),
        ("abc12345", "strong"),
        ("ab1", "weak"),
        ("abcdefgh1", "strong"),
    ],
)
def test_password_strength(password, expected):
    assert password_strength(password) == expected
