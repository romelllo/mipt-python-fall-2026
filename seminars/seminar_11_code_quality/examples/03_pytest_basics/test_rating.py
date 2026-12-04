"""Блок 2: тесты для модуля rating.py.

Запуск (из корня репозитория):

    uv run pytest seminars/seminar_11_code_quality/examples/03_pytest_basics

Попробуйте сломать rating.py: замените в is_valid_rating «<= 10» на «< 10»
и запустите тесты снова. Какие тесты упали и что показал pytest?
"""

import pytest
from rating import is_valid_rating, parse_rating

# =============================================================================
# Классы эквивалентности: по одному значению внутри и вне диапазона
# =============================================================================


def test_rating_inside_range_is_valid():
    assert is_valid_rating(5)


def test_rating_above_range_is_invalid():
    assert not is_valid_rating(15)


# =============================================================================
# Граничные значения: края диапазона и соседние с ними числа
# =============================================================================


def test_lowest_rating_is_valid():
    assert is_valid_rating(1)


def test_highest_rating_is_valid():
    assert is_valid_rating(10)


def test_zero_rating_is_invalid():
    assert not is_valid_rating(0)


def test_eleven_rating_is_invalid():
    assert not is_valid_rating(11)


# =============================================================================
# Проверка исключений
# =============================================================================


def test_parse_rating_returns_number():
    assert parse_rating("7") == 7


def test_parse_rating_out_of_range_raises():
    with pytest.raises(ValueError, match="от 1 до 10"):
        parse_rating("11")


def test_parse_rating_not_a_number_raises():
    with pytest.raises(ValueError):
        parse_rating("семь")


# =============================================================================
# Параметризация: один тест — много наборов данных
# =============================================================================


@pytest.mark.parametrize(
    ("rating", "expected"),
    [
        (0, False),
        (1, True),
        (10, True),
        (11, False),
    ],
)
def test_rating_boundaries(rating, expected):
    assert is_valid_rating(rating) == expected
