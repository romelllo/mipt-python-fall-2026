"""Задание 3.1. Фикстура и покрытие.

Запуск тестов (из корня репозитория):

    uv run pytest seminars/seminar_11_code_quality/exercises/starter/task_3_1

Запуск с измерением покрытия:

    uv run pytest seminars/seminar_11_code_quality/exercises/starter/task_3_1 --cov=library --cov-report=term-missing

1. В обоих тестах повторяется подготовка библиотеки. Вынесите её в фикстуру.
2. Измерьте покрытие и допишите тесты, чтобы покрыть все строки library.py.
"""

from library import Library

# TODO: создайте фикстуру — библиотеку с тремя книгами из тестов ниже


def test_available_books_sorted():
    # TODO: получите библиотеку из фикстуры вместо этих четырёх строк
    library = Library()
    library.add_book("Мастер и Маргарита")
    library.add_book("Война и мир")
    library.add_book("Евгений Онегин")
    assert library.available() == [
        "Война и мир",
        "Евгений Онегин",
        "Мастер и Маргарита",
    ]


def test_taken_book_is_not_available():
    # TODO: получите библиотеку из фикстуры вместо этих четырёх строк
    library = Library()
    library.add_book("Мастер и Маргарита")
    library.add_book("Война и мир")
    library.add_book("Евгений Онегин")
    library.take("Война и мир")
    assert "Война и мир" not in library.available()


# TODO: добавьте тесты для строк, которые не покрыты по отчёту pytest-cov
