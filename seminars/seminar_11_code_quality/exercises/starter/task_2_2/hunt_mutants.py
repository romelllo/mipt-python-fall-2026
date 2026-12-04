"""Задание 2.2. Проверка: сколько мутантов поймали ваши тесты.

Запуск (из корня репозитория):

    uv run python seminars/seminar_11_code_quality/exercises/starter/task_2_2/hunt_mutants.py

Скрипт запускает ваши тесты из test_ticket.py сначала на правильной версии
функции (ticket.py), а потом на каждом мутанте из папки mutants/. Мутант
пойман, если хотя бы один тест на нём упал. Этот файл менять не нужно.
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
TESTS = HERE / "test_ticket.py"


def run_tests(implementation: Path) -> subprocess.CompletedProcess[str]:
    """Запустить test_ticket.py, подставив implementation вместо ticket.py."""
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(implementation, Path(tmp) / "ticket.py")
        shutil.copy(TESTS, Path(tmp) / "test_ticket.py")
        return subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
            cwd=tmp,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )


def main() -> None:
    result = run_tests(HERE / "ticket.py")
    if result.returncode == 5:
        print("В test_ticket.py нет ни одного теста.")
        return
    if result.returncode != 0:
        print("Тесты падают на правильной версии функции — исправьте тесты.\n")
        print(result.stdout)
        return
    print("Правильная версия: все тесты прошли.\n")

    mutants = sorted(HERE.glob("mutants/mutant_*.py"))
    caught = 0
    for mutant in mutants:
        if run_tests(mutant).returncode == 0:
            print(f"{mutant.stem}: выжил — тесты его не заметили")
        else:
            print(f"{mutant.stem}: пойман")
            caught += 1

    print(f"\nПоймано {caught} из {len(mutants)}")
    if caught == len(mutants):
        print("Все мутанты пойманы!")


if __name__ == "__main__":
    main()
