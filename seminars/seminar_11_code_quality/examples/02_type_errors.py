"""Блок 1: ошибки, которые ty находит без запуска программы.

Проверка типов (из корня репозитория):

    uv run ty check seminars/seminar_11_code_quality/examples/02_type_errors.py

Программа упадёт уже на первой ошибке, а ty показывает все ошибки сразу,
в том числе ту, что проявится только при редком вводе.

ty пропускает этот файл при проверке всего проекта (см. [tool.ty.src]
в pyproject.toml), поэтому ошибки остаются в нём для демонстрации.
"""

PROMO_CODES = {"SALE10": 0.1, "SALE25": 0.25}


def get_discount(code: str) -> float | None:
    """Скидка по промокоду или None, если такого промокода нет."""
    return PROMO_CODES.get(code)


def apply_discount(price: float, discount: float) -> float:
    """Цена со скидкой, округлённая до копеек."""
    return round(price * (1 - discount), 2)


def format_price(price: float) -> str:
    """Строка с ценой для чека."""
    return "Итого: " + price + " ₽"


code = input("Промокод: ")

# Ошибка 1: get_discount может вернуть None, а apply_discount ждёт число
print(apply_discount(1000, get_discount(code)))

# Ошибка 2: input() возвращает строку, а не число
print(apply_discount(input("Цена: "), 0.1))

# Ошибка 3 — внутри format_price: строку нельзя сложить с числом
print(format_price(900.0))
