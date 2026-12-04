"""Блок 1: код, который работает, но написан неаккуратно.

Посмотрите, что скажет о нём ruff (из корня репозитория):

    uv run ruff check seminars/seminar_11_code_quality/examples/01_messy_code.py

Краткий отчёт — по одной строке на замечание:

    uv run ruff check --output-format concise seminars/seminar_11_code_quality/examples/01_messy_code.py

Что можно, ruff исправит сам (--fix), а форматтер расставит пробелы и переносы:

    uv run ruff check --fix seminars/seminar_11_code_quality/examples/01_messy_code.py
    uv run ruff format seminars/seminar_11_code_quality/examples/01_messy_code.py

Ruff пропускает этот файл при проверке всего проекта (см. extend-exclude
в pyproject.toml), поэтому замечания остаются в нём для демонстрации. Если вы
исправили файл, вернуть исходную версию можно командой
git restore seminars/seminar_11_code_quality/examples/01_messy_code.py
"""
import math, random


def total_price(prices, discount = None):
    total=0
    for price in prices: total+=price
    if discount == None:
        return total
    result = total * (1 - discount)
    return total * (1 - discount)


def read_price(text):
    try:
        return float(text)
    except:
        print(f"Это не число")
        return 0


prices = [read_price("120"), read_price("80.5"), read_price("сто")]
print(total_price(prices))
print(total_price(prices, discount=0.1))
