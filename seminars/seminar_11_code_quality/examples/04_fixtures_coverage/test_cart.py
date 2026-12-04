"""Блок 3: фикстуры и покрытие кода тестами.

Запуск тестов (из корня репозитория):

    uv run pytest seminars/seminar_11_code_quality/examples/04_fixtures_coverage

Запуск с измерением покрытия: какие строки cart.py тесты не выполнили?

    uv run pytest seminars/seminar_11_code_quality/examples/04_fixtures_coverage --cov=cart --cov-report=term-missing

Тесты здесь покрывают cart.py не полностью — так задумано, чтобы показать
отчёт о покрытии. Допишите тесты для непокрытых строк и добейтесь 100%.
"""

import pytest
from cart import Cart

# =============================================================================
# Фикстуры: подготовка данных для тестов
# =============================================================================


@pytest.fixture
def empty_cart():
    """Пустая корзина."""
    return Cart()


@pytest.fixture
def cart():
    """Корзина с двумя товарами на 1000 ₽."""
    cart = Cart()
    cart.add("книга", 600)
    cart.add("ручка", 100, quantity=4)
    return cart


# =============================================================================
# Тесты получают фикстуры как аргументы — по имени функции-фикстуры
# =============================================================================


def test_empty_cart_total_is_zero(empty_cart):
    assert empty_cart.total() == 0


def test_cart_total(cart):
    assert cart.total() == 1000


def test_add_same_item_increases_quantity(cart):
    cart.add("ручка", 100)
    assert cart.items["ручка"] == (100, 5)


def test_remove_item(cart):
    cart.remove("книга")
    assert cart.total() == 400


def test_promo_code_gives_discount(cart):
    cart.apply_promo("SALE10")
    assert cart.total() == 900


def test_fixture_is_created_for_each_test(cart):
    # Предыдущие тесты меняли корзину, но каждый тест получает новую
    assert cart.total() == 1000
