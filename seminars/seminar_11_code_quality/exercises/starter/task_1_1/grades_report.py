"""Задание 1.1. Почините код по отчёту линтера.

Программа считает средний балл студентов и печатает отчёт. Она работает,
но написана неаккуратно. Проверьте её линтером (из корня репозитория):

    uv run ruff check --output-format concise seminars/seminar_11_code_quality/exercises/starter/task_1_1/grades_report.py

1. Исправьте автоматически всё, что ruff умеет исправлять сам.
2. Остальные замечания исправьте вручную. Что означает код замечания,
   объясняет команда uv run ruff rule <код>, например uv run ruff rule E711.
3. Отформатируйте файл.

Готово, когда ruff выводит All checks passed!, а программа печатает тот же
отчёт, что и до исправлений.
"""
import sys, os
import json
from pathlib import Path


def average(scores = []):
    if len(scores)==0:
        return None
    total=0
    for s in scores: total += s
    return total/len(scores)


def is_excellent(score):
    if score >= 90:
        return True
    else:
        return False


def load_grades(path):
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except:
        print(f"Не удалось прочитать файл")
        return {}


def print_report(grades):
    l = []
    for name, scores in grades.items():
        avg = average(scores)
        if avg == None:
            print("{}: оценок нет".format(name))
            continue
        status = "отличник" if is_excellent(avg) == True else ""
        l.append(name)
        print(f"{name}: {avg:.1f} {status}")
    count = len(l)


grades = {"Аня": [95, 88, 92], "Борис": [70, 81], "Вера": []}
print_report(grades)
