"""Блок 2: модуль, который мы тестируем.

Оценка фильма — целое число от 1 до 10. Тесты к модулю — в test_rating.py.
"""


def is_valid_rating(rating: int) -> bool:
    """Проверить, что оценка лежит в диапазоне от 1 до 10.

    Args:
        rating: оценка фильма

    Returns:
        True, если оценка от 1 до 10 включительно
    """
    return 1 <= rating <= 10


def parse_rating(text: str) -> int:
    """Превратить строку, введённую пользователем, в оценку.

    Args:
        text: строка с оценкой, например "7"

    Returns:
        Оценка — целое число от 1 до 10

    Raises:
        ValueError: если строка — не целое число или число вне диапазона
    """
    rating = int(text)
    if not is_valid_rating(rating):
        raise ValueError(f"Оценка должна быть от 1 до 10, получено {rating}")
    return rating
