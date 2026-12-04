"""Задание 2.2. Охота на мутантов.

В папке mutants/ лежат шесть «мутантов» — версий get_ticket_price с ошибками.
Напишите тесты, которые проходят на правильной версии (ticket.py) и падают
на каждом мутанте. Не подглядывайте в mutants/: тесты нужно строить по
описанию функции в докстринге ticket.py.

Запуск тестов (из корня репозитория):

    uv run pytest seminars/seminar_11_code_quality/exercises/starter/task_2_2

Проверка, сколько мутантов поймали ваши тесты:

    uv run python seminars/seminar_11_code_quality/exercises/starter/task_2_2/hunt_mutants.py
"""

import pytest  # noqa: F401 — понадобится для проверки исключения
from ticket import get_ticket_price


def test_adult_pays_full_price():
    assert get_ticket_price(30) == 500


# TODO: добавьте тесты для остальных классов эквивалентности
# TODO: добавьте тесты для граничных значений
# TODO: проверьте, что при отрицательном возрасте функция бросает исключение
