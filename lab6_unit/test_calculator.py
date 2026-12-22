import pytest
from calculator import Calculator


# ---------- Фикстура ----------
@pytest.fixture
def calc():
    """
    Фикстура создаёт свежий экземпляр Calculator для каждого теста.
    Так тесты изолированы друг от друга.
    """
    return Calculator()


# ---------- 1. Обычные тесты без параметризации ----------
class TestAdd:
    def test_add_positive(self, calc):
        # Arrange
        a, b = 2, 3
        # Act
        result = calc.add(a, b)
        # Assert
        assert result == 5

    def test_add_negative(self, calc):
        assert calc.add(-2, -3) == -5

    def test_add_zero(self, calc):
        assert calc.add(0, 0) == 0


# ---------- 2. Параметризация для сложения ----------
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (-1, 1, 0),
        (0, 5, 5),
        (2.5, 2.5, 5.0),
        (10**6, 10**6, 2 * 10**6),
    ],
    ids=[
        "positive",
        "sum_to_zero",
        "with_zero",
        "floats",
        "big_numbers",
    ],
)
def test_add_parametrized(calc, a, b, expected):
    assert calc.add(a, b) == expected


# ---------- Параметризация вычитания и умножения ----------
@pytest.mark.parametrize(
    "a, b, expected",
    [(5, 3, 2), (0, 0, 0), (-5, -3, -2), (2.5, 1.5, 1.0)],
)
def test_subtract(calc, a, b, expected):
    assert calc.subtract(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [(2, 3, 6), (-2, 3, -6), (0, 100, 0), (1.5, 2, 3.0)],
)
def test_multiply(calc, a, b, expected):
    assert calc.multiply(a, b) == expected


# ---------- 3. Деление + проверка исключения ----------
@pytest.mark.parametrize(
    "a, b, expected",
    [(10, 2, 5), (10, 4, 2.5), (-9, 3, -3), (0, 5, 0)],
)
def test_divide_ok(calc, a, b, expected):
    assert calc.divide(a, b) == expected


def test_divide_by_zero_raises(calc):
    """Проверяем, что деление на 0 бросает ValueError."""
    with pytest.raises(ValueError) as exc_info:
        calc.divide(10, 0)
    # Дополнительно проверяем текст сообщения
    assert "ноль" in str(exc_info.value).lower()


@pytest.mark.parametrize("a", [1, -1, 0, 100])
def test_divide_by_zero_parametrized(calc, a):
    """Деление на ноль — при любом числителе."""
    with pytest.raises(ValueError):
        calc.divide(a, 0)


# ---------- 4. Тесты для is_prime_number ----------
@pytest.mark.parametrize(
    "n, expected",
    [
        (2, True),
        (3, True),
        (5, True),
        (7, True),
        (11, True),
        (97, True),
        (1, False),
        (0, False),
        (-5, False),
        (4, False),
        (9, False),
        (100, False),
        (2**31 - 1, True),  # 2147483647 — простое число Мерсенна
    ],
    ids=[
        "2_prime", "3_prime", "5_prime", "7_prime", "11_prime",
        "97_prime", "1_not_prime", "0_not_prime", "negative_not_prime",
        "4_not_prime", "9_not_prime", "100_not_prime", "mersenne_prime",
    ],
)
def test_is_prime_number(calc, n, expected):
    assert calc.is_prime_number(n) is expected


def test_is_prime_number_type_error(calc):
    """Не-целое число должно вызывать TypeError."""
    with pytest.raises(TypeError):
        calc.is_prime_number(2.5)
