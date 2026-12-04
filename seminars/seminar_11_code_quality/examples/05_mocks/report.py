"""Подмена метода класса (для самостоятельного изучения).

Класс DataProvider будто бы читает данные из базы данных: это медленно, а в
тестах базы данных может и не быть. Тесты к модулю — в test_report.py.
"""

import time


class DataProvider:
    """Источник данных, например база данных."""

    def get_data(self) -> dict[str, str]:
        """Прочитать запись из базы данных (медленно)."""
        time.sleep(2)
        return {"field1": "значение1", "field2": "значение2"}


def build_report(provider: DataProvider) -> str:
    """Собрать строку отчёта из записи, которую вернул provider."""
    data = provider.get_data()
    return f"{data['field1']} / {data['field2']}"
