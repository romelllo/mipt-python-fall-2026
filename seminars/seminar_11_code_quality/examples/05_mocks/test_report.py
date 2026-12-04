"""Подмена метода класса (для самостоятельного изучения).

Запуск (из корня репозитория):

    uv run pytest seminars/seminar_11_code_quality/examples/05_mocks/test_report.py
"""

from report import DataProvider, build_report


def test_build_report(mocker):
    # Подменяем метод get_data у класса: он вернёт заготовленный словарь
    mock_get_data = mocker.patch(
        "report.DataProvider.get_data",
        return_value={"field1": "a", "field2": "b"},
    )
    assert build_report(DataProvider()) == "a / b"
    mock_get_data.assert_called_once()


def test_build_report_with_fake_provider():
    # Без pytest-mock: наследник DataProvider с быстрым get_data
    class FakeProvider(DataProvider):
        def get_data(self) -> dict[str, str]:
            return {"field1": "x", "field2": "y"}

    assert build_report(FakeProvider()) == "x / y"
