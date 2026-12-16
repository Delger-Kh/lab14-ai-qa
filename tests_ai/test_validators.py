import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("a@b.co", True),
        ("first.last@example.org", True),
        ("plainaddress", False),  # No @
        ("a@@b.co", False),  # More than one @
        ("@b.co", False),  # Empty local part
        ("a@bco", False),  # No dot after @
        ("a@test.com", False),  # The excluded test.com domain
        ("a@sub.test.com", True),  # Domain is not exactly test.com
    ],
)
def test_is_valid_email_specification(email, expected):
    assert is_valid_email(email) is expected


@pytest.mark.parametrize(
    ("password", "expected"),
    [
        ("Abc1234", "weak"),  # 7 characters: below the minimum length
        ("Abc12345", "strong"),  # 8 characters with a letter and a digit
        ("abcdefgh", "medium"),  # Length >= 8, no digit
        ("12345678", "medium"),  # Length >= 8, no letter
        ("!!!!!!!!", "medium"),  # Length >= 8, neither a digit nor a letter
        ("abcdefg1", "strong"),  # Boundary length 8 with both required kinds
    ],
)
def test_password_strength_specification(password, expected):
    assert password_strength(password) == expected


# ТОДРУУЛАХ АСУУЛТ: test.com-ийн дэд домэйн (sub.test.com) болон том/жижиг
# үсгийн ялгаатай домэйныг (Test.com) мөн хориглох ёстой юу?

# --- Өөрөө нэмсэн (AI биш): спецификаци тодорхойгүй тохиолдлуудад сонгосон тайлбар ---
# A@TEST.COM: домэйн нэр том/жижиг үсэг ялгахгүй (DNS стандарт) тул test.com домэйн мөн -> False.
# a@.com: дүрэм 2 "'@'-ийн дараа дор хаяж нэг '.'" -> '.com' хангана; спецификацид байхгүй
#         нэмэлт дүрэм зохиохгүйн тулд үг үсгээр нь уншив -> True.
@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("A@TEST.COM", False),
        ("a@Test.Com", False),
        ("a@.com", True),
    ],
)
def test_is_valid_email_ambiguous_choices(email, expected):
    assert is_valid_email(email) is expected
