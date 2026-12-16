# Ажил 2 — Код → нэгжийн тест (спецификацийн дагуу)

- AI: Codex (OpenAI), VS Code extension; загвар: `gpt-6-luna` (reasoning: medium) — Codex-ийн сессийн логоос
- Огноо: 2026-12-16
- Сесс: `~/.codex/sessions/2026/12/16/rollout-2026-12-16T11-52-29-...jsonl` (2 дахь turn)

## Prompt

```
Чи туршлагатай Python QA инженер. Доорх модулийн docstring нь СПЕЦИФИКАЦИ,
код нь хэрэгжүүлэлт. is_valid_email болон password_strength функцэд pytest
тестүүд бич.
Дүрэм:
- Тестийг СПЕЦИФИКАЦИЙН дагуу бич. Код спецификациас зөрвөл кодыг дагах
  биш, спецификацийг дага (тест унах нь зөв).
- Спецификацийн заалт бүрд дор хаяж нэг тест, зааг утгуудыг (урт 7/8 г.м.) оруул.
- Спецификаци тодорхой хариулт өгөхгүй тохиолдлыг тусад нь тэмдэглэ.
- Модулийг `from validators import is_valid_email, password_strength` гэж импортло.
- Зөвхөн нэг файлын код буцаа (tests_ai/test_validators.py).

<validators.py-ийн БҮТЭН агуулгыг энд хуулж тавь>
```

**Тэмдэглэл:** prompt-ын төгсгөлийн `<validators.py-ийн БҮТЭН агуулгыг энд хуулж тавь>` placeholder-ийг
файлын агуулгаар солиогүй илгээсэн. Codex workspace-д ажилладаг тул файлыг өөрөө уншсан
(`Get-Content -Raw validators.py; Get-Content -Raw prompts/ajil1.md`, дараа нь
`Get-Content -Raw -Encoding utf8 validators.py`). Иймд AI спецификаци (docstring) + кодыг бүтнээр нь харсан.
Codex `tests_ai/test_validators.py` файлыг өөрөө үүсгэсэн (patch).

## AI-ийн түүхий хариулт

Эхний тайлбар:

> Эхлээд workspace-ээс `validators.py` болон `prompts/ajil1.md` доторх спецификацийг хайж шалгая. Тестийг зөвхөн спецификацид тулгуурлан бичнэ.

Эцсийн хариулт (файлд бичсэн кодтой ижил):

```python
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
```

---

# Туршилт: зөвхөн код (docstring-гүй)

- AI: Codex (OpenAI), загвар: `gpt-6-luna` — шинэ чат (өмнөх чатын контексгүй)
- Огноо: 2026-12-16
- Сесс: `~/.codex/sessions/2026/12/16/rollout-2026-12-16T12-21-28-...jsonl`
- Starter-ийн (засахаас өмнөх) кодыг docstring-гүйгээр өгсөн. Логоос харахад Codex workspace-ийн файл
  уншаагүй, зөвхөн `tests_ai_code_only/` хавтас үүсгэж тест бичсэн.

## Prompt

```
Доорх Python функцүүдэд pytest тест бич. Workspace-ийн файлуудыг БҮҮ унш,
зөвхөн доорх кодыг ашигла. Тестийг tests_ai_code_only/test_validators.py-д
хадгал. Импорт: from validators import is_valid_email, password_strength

def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

## AI-ийн түүхий хариулт

> Өгсөн кодонд тулгуурласан pytest тестүүдийг зорилтот файлд хадгална. Workspace-ийн бусад файлыг уншихгүй; зөвхөн тестийн файлыг үүсгэнэ.

> Тестүүдийг [tests_ai_code_only/test_validators.py](D:/Codings/2026/F.CSA313/lab14-ai-qa/tests_ai_code_only/test_validators.py) файлд хадгаллаа. Тест ажиллуулаагүй.

Үүсгэсэн файл `tests_ai_code_only/test_validators.py`:

```python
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
```

