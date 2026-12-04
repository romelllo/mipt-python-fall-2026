"""Задание 3.2. Модуль, который нужно протестировать (его менять не нужно).

Курс валют берётся с сайта ЦБ, как в задании 3.3 семинара 10.
"""

import httpx

URL = "https://www.cbr-xml-daily.ru/daily_json.js"


def get_rate(code: str) -> float:
    """Курс валюты к рублю по данным ЦБ (запрос в интернет).

    Args:
        code: код валюты, например "USD"

    Returns:
        Сколько рублей стоит одна единица валюты
    """
    response = httpx.get(URL, timeout=5)
    response.raise_for_status()
    valute = response.json()["Valute"][code]
    return valute["Value"] / valute["Nominal"]


def convert(amount: float, code: str) -> float:
    """Перевести сумму из валюты в рубли.

    Args:
        amount: сумма в валюте
        code: код валюты, например "USD"

    Returns:
        Сумма в рублях, округлённая до копеек

    Raises:
        ValueError: если сумма отрицательная
    """
    if amount < 0:
        raise ValueError("Сумма не может быть отрицательной")
    return round(amount * get_rate(code), 2)
