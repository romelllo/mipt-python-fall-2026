"""Блок 3: игра «угадай число» с медленной и случайной зависимостью.

Тесты к модулю — в test_lucky.py. Запуск игры:

    python seminars/seminar_11_code_quality/examples/05_mocks/lucky.py
"""

import random
import time


def get_lucky_number() -> int:
    """Счастливое число от 1 до 10.

    Функция «долго думает» (2 секунды), как будто обращается к базе данных
    или к внешнему сервису, а результат каждый раз разный.
    """
    time.sleep(2)
    return random.randint(1, 10)


def play(guess: int) -> str:
    """Сравнить догадку игрока со счастливым числом."""
    lucky_number = get_lucky_number()
    if guess == lucky_number:
        return "Угадали!"
    return f"Не угадали, было {lucky_number}"


if __name__ == "__main__":
    print(play(int(input("Ваше число от 1 до 10: "))))
