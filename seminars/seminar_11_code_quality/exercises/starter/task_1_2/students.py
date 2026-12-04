"""Задание 1.2. Найдите ошибки с помощью ty.

Проверьте программу (из корня репозитория):

    uv run ty check seminars/seminar_11_code_quality/exercises/starter/task_1_2/students.py

1. ty находит в программе три ошибки. Исправьте их так, чтобы программа
   работала по смыслу.
2. Функция is_passed написана без аннотаций типов, и ty не проверяет, с чем
   её вызывают. Добавьте аннотации — ty найдёт ещё одну ошибку. Исправьте её.

Готово, когда ty выводит All checks passed!, а программа работает без ошибок.
"""


def average(scores: list[int]) -> float:
    """Средний балл."""
    return sum(scores) / len(scores)


def find_score(scores: dict[str, int], name: str) -> int | None:
    """Балл студента или None, если студента нет в журнале."""
    return scores.get(name)


def describe(name: str, score: int) -> str:
    """Строка для отчёта."""
    return "Студент " + name + " набрал " + score + " баллов"


def is_passed(score, threshold):
    """Сдан ли экзамен: балл не ниже порога."""
    return score >= threshold


journal = {"Аня": 90, "Борис": 75}

print(average(list(journal.values())))
print(describe("Аня", journal["Аня"]))
print(is_passed(journal["Борис"], "60"))

name = input("Имя студента: ")
print(f"С бонусом: {find_score(journal, name) + 10}")

scores_text = input("Баллы через пробел: ").split()
print(f"Средний балл: {average(scores_text):.1f}")
