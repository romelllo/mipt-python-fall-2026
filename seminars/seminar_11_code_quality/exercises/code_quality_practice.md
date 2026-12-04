# Практические задания: Контроль качества программного кода

## Подготовка

Все команды выполняются из **корня репозитория курса**. Один раз установите
зависимости проекта вместе с инструментами разработки (ruff, ty, pytest,
pytest-mock, pytest-cov):

```bash
uv sync --all-extras
```

Все инструменты запускаются через `uv run`. Для каждого задания команда запуска
указана в условии и в докстринге заготовки. Пути длинные — набирайте первые буквы
папки и нажимайте Tab, оболочка допишет остальное.

Примеры кода к каждой части — в папке [`../examples/`](../examples/).

> **Как работать с заданиями:** прочитайте условие, выполните его сами и только потом
> раскройте решение для сверки. Заготовки лежат в папке [`starter/`](starter/).
> В каждой части две задачи; если остаётся время, переходите к разделу
> [«Для самостоятельной работы»](#для-самостоятельной-работы).

---

## Часть 1: Статический анализ: ruff и ty

> **Теория:** [README.md — Блок 1](../README.md#блок-1-статический-анализ-ruff-и-ty-10-мин) | **Примеры:** [`examples/01_messy_code.py`](../examples/01_messy_code.py), [`examples/02_type_errors.py`](../examples/02_type_errors.py)

В этой части код писать почти не нужно: вы запускаете инструмент, читаете его
отчёт и исправляете то, что он нашёл.

### Задание 1.1

Заготовка: [`starter/task_1_1/grades_report.py`](starter/task_1_1/grades_report.py)

Программа считает средний балл студентов и печатает отчёт. Она работает, но
написана неаккуратно. Сначала запустите её и запомните, что она выводит:

```bash
python seminars/seminar_11_code_quality/exercises/starter/task_1_1/grades_report.py
```

Затем проверьте её линтером:

```bash
uv run ruff check --output-format concise seminars/seminar_11_code_quality/exercises/starter/task_1_1/grades_report.py
```

1. Исправьте автоматически всё, что ruff умеет исправлять сам.
2. Остальные замечания исправьте вручную. Если непонятно, что означает
   замечание, — `uv run ruff rule <код>`.
3. Отформатируйте файл.

Готово, когда ruff выводит `All checks passed!`, а программа печатает тот же
отчёт, что и до исправлений.

<details>
<summary>Подсказка</summary>

- `ruff check --fix <файл>` исправит 6 замечаний, отмеченных `[*]`, и останется 8.
- **B006** — список `[]` как значение по умолчанию создаётся один раз и общий для
  всех вызовов. Функцию `average` никогда не вызывают без аргумента, так что
  значение по умолчанию можно просто убрать.
- **E722** — `except` без типа перехватывает всё, даже Ctrl+C. Укажите, какие
  ошибки возможны при чтении JSON-файла (это разбирали на
  [семинаре 8](../../seminar_08_error_handling/README.md#типичные-ошибки-новичков)).
- **SIM103** — `if условие: return True else: return False` — то же, что
  `return условие`.
- **F841** — переменную `count` посчитали, но не использовали: либо выведите её,
  либо удалите вместе со списком.
- `ruff format <файл>` расставит пробелы и переносы строк.

</details>

<details>
<summary>Решение</summary>

```bash
uv run ruff check --fix seminars/seminar_11_code_quality/exercises/starter/task_1_1/grades_report.py
# ... ручные исправления ...
uv run ruff format seminars/seminar_11_code_quality/exercises/starter/task_1_1/grades_report.py
uv run ruff check seminars/seminar_11_code_quality/exercises/starter/task_1_1/grades_report.py
```

Код после исправлений (без докстринга модуля):

```python
import json


def average(scores):
    if len(scores) == 0:
        return None
    total = 0
    for s in scores:
        total += s
    return total / len(scores)


def is_excellent(score):
    return score >= 90


def load_grades(path):
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        print("Не удалось прочитать файл")
        return {}


def print_report(grades):
    names = []
    for name, scores in grades.items():
        avg = average(scores)
        if avg is None:
            print(f"{name}: оценок нет")
            continue
        status = "отличник" if is_excellent(avg) else ""
        names.append(name)
        print(f"{name}: {avg:.1f} {status}")
    print(f"Студентов с оценками: {len(names)}")


grades = {"Аня": [95, 88, 92], "Борис": [70, 81], "Вера": []}
print_report(grades)
```

| Код | Что было | Что стало |
|-----|----------|-----------|
| E401, I001, F401 | `import sys, os` и неиспользуемые импорты | Только `import json` (исправил `--fix`) |
| F541, UP032 | f-строка без `{}`, вызов `.format()` | Обычная строка и f-строка (исправил `--fix`) |
| B006 | `def average(scores = [])` | `def average(scores)` |
| E701 | Тело цикла на одной строке с `for` | Тело на отдельной строке |
| SIM103 | `if ...: return True else: return False` | `return score >= 90` |
| E722 | `except:` | `except (OSError, json.JSONDecodeError):` |
| E741 | Переменная `l` (похожа на `1` и `I`) | `names` |
| E711, E712 | `== None`, `== True` | `is None` и просто условие |
| F841 | `count` не используется | Количество выводится |

</details>

### Задание 1.2

Заготовка: [`starter/task_1_2/students.py`](starter/task_1_2/students.py)

Проверьте программу на ошибки типов:

```bash
uv run ty check seminars/seminar_11_code_quality/exercises/starter/task_1_2/students.py
```

1. ty находит три ошибки. Исправьте их так, чтобы программа работала по смыслу:
   для студента, которого нет в журнале, она должна выводить сообщение, а не
   падать.
2. Функция `is_passed` написана без аннотаций типов, и ty не проверяет, с чем её
   вызывают. Добавьте аннотации — ty найдёт ещё одну ошибку. Исправьте и её.

Готово, когда ty выводит `All checks passed!`, а программа работает без ошибок:

```
82.5
Студент Аня набрал 90 баллов
True
Имя студента: Вера
Студента Вера нет в журнале
Баллы через пробел: 70 75
Средний балл: 72.5
```

<details>
<summary>Подсказка</summary>

- Строку с числом удобнее всего собрать f-строкой.
- `find_score` возвращает `int | None`. Прежде чем прибавлять бонус, проверьте
  результат на `None` — после такой проверки ty знает, что дальше там `int`.
- `split()` возвращает список строк, а `average` ждёт список чисел.
- `is_passed` сравнивает два балла — оба параметра целые числа, результат —
  `bool`.

</details>

<details>
<summary>Решение</summary>

```python
def describe(name: str, score: int) -> str:
    """Строка для отчёта."""
    return f"Студент {name} набрал {score} баллов"


def is_passed(score: int, threshold: int) -> bool:
    """Сдан ли экзамен: балл не ниже порога."""
    return score >= threshold


journal = {"Аня": 90, "Борис": 75}

print(average(list(journal.values())))
print(describe("Аня", journal["Аня"]))
print(is_passed(journal["Борис"], 60))

name = input("Имя студента: ")
score = find_score(journal, name)
if score is None:
    print(f"Студента {name} нет в журнале")
else:
    print(f"С бонусом: {score + 10}")

scores_text = input("Баллы через пробел: ").split()
scores = [int(text) for text in scores_text]
print(f"Средний балл: {average(scores):.1f}")
```

После добавления аннотаций к `is_passed` ty сообщает:
`Expected int, found Literal["60"]` — порог передан строкой. Без исправления
программа упала бы с `TypeError` при сравнении `75 >= "60"`.

</details>

---

## Часть 2: Тесты на pytest

> **Теория:** [README.md — Блок 2](../README.md#блок-2-тесты-на-pytest-10-мин) | **Примеры:** [`examples/03_pytest_basics/`](../examples/03_pytest_basics/)

### Задание 2.1

Заготовки: [`starter/task_2_1/leap.py`](starter/task_2_1/leap.py) (функция, её
менять не нужно) и [`starter/task_2_1/test_leap.py`](starter/task_2_1/test_leap.py)
(тесты)

Функция `is_leap_year(year)` проверяет, високосный ли год. Правило: год
високосный, если делится на 4, но не делится на 100; годы, которые делятся на 400,
тоже високосные.

1. Разбейте годы на классы эквивалентности по этому правилу и напишите по одному
   тесту на каждый класс. Один тест уже написан.
2. Запустите тесты:

   ```bash
   uv run pytest seminars/seminar_11_code_quality/exercises/starter/task_2_1
   ```

3. Сломайте функцию в `leap.py`: уберите проверку деления на 400. Запустите тесты.
   Какой тест упал? Что показал pytest? Верните функцию обратно.

<details>
<summary>Подсказка</summary>

Пройдите по правилу шаг за шагом: на каждом «если» год попадает в новый класс.
Получается четыре класса: не делится на 4; делится на 4, но не на 100; делится
на 100, но не на 400; делится на 400.

</details>

<details>
<summary>Решение</summary>

```python
from leap import is_leap_year


def test_year_divisible_by_4_is_leap():
    assert is_leap_year(2024)


def test_year_not_divisible_by_4_is_not_leap():
    assert not is_leap_year(2023)


def test_year_divisible_by_100_is_not_leap():
    assert not is_leap_year(1900)


def test_year_divisible_by_400_is_leap():
    assert is_leap_year(2000)
```

Без проверки деления на 400 падает только последний тест:

```
FAILED .../test_leap.py::test_year_divisible_by_400_is_leap
    assert is_leap_year(2000)
E   assert False
E    +  where False = is_leap_year(2000)
```

Если бы мы не выделили класс «делится на 400», ни один тест не заметил бы эту
ошибку.

</details>

### Задание 2.2. Охота на мутантов

Заготовки: [`starter/task_2_2/ticket.py`](starter/task_2_2/ticket.py) (функция, её
менять не нужно) и [`starter/task_2_2/test_ticket.py`](starter/task_2_2/test_ticket.py)
(тесты)

Функция `get_ticket_price(age)` возвращает цену билета в музей:

| Возраст | Цена |
|---------|------|
| до 7 лет | бесплатно |
| от 7 до 17 лет включительно | 200 ₽ |
| от 18 до 64 лет включительно | 500 ₽ |
| от 65 лет | 250 ₽ |
| отрицательный | `ValueError` |

В папке `starter/task_2_2/mutants/` лежат шесть **мутантов** — копий функции,
в каждую из которых внесена одна небольшая ошибка, например `<=` вместо `<`.
Хорошие тесты проходят на правильной функции и падают на каждом мутанте —
«ловят» его. Не открывайте файлы мутантов: тесты нужно строить по описанию
функции, а не по известным ошибкам.

1. **Тест-дизайн.** Выпишите на бумаге классы эквивалентности и граничные
   значения: какие возрасты проверить и какая цена ожидается для каждого.
2. **Тесты.** Допишите тесты в `test_ticket.py` и убедитесь, что они проходят:

   ```bash
   uv run pytest seminars/seminar_11_code_quality/exercises/starter/task_2_2
   ```

3. **Охота.** Запустите проверку — она прогонит ваши тесты на каждом мутанте:

   ```bash
   uv run python seminars/seminar_11_code_quality/exercises/starter/task_2_2/hunt_mutants.py
   ```

   ```
   Правильная версия: все тесты прошли.

   mutant_1: выжил — тесты его не заметили
   ...
   mutant_6: пойман

   Поймано 2 из 6
   ```

   Если кто-то из мутантов выжил, подумайте, какое значение вы не проверили,
   добавьте тест и запустите проверку снова. Цель — поймать всех шестерых.

<details>
<summary>Подсказка</summary>

- Классов эквивалентности пять: четыре возрастные группы и отрицательный возраст.
  Тесты по одному значению на класс поймают только двух мутантов.
- Остальные мутанты прячутся на границах групп. Для каждой границы проверьте
  оба соседних значения: последний возраст одной группы и первый — следующей.
- Отрицательный возраст проверяется через `pytest.raises`.
- Чтобы не писать десяток одинаковых тестов, используйте
  `@pytest.mark.parametrize`.

</details>

<details>
<summary>Решение</summary>

```python
import pytest

from ticket import get_ticket_price


@pytest.mark.parametrize(
    ("age", "price"),
    [
        (0, 0),  # граница: самый младший посетитель
        (3, 0),  # класс «до 7 лет»
        (6, 0),  # граница
        (7, 200),  # граница
        (10, 200),  # класс «7–17 лет»
        (17, 200),  # граница
        (18, 500),  # граница
        (30, 500),  # класс «18–64 года»
        (64, 500),  # граница
        (65, 250),  # граница
        (70, 250),  # класс «от 65 лет»
    ],
)
def test_ticket_price(age, price):
    assert get_ticket_price(age) == price


def test_negative_age_raises():
    with pytest.raises(ValueError):
        get_ticket_price(-1)
```

Какие ошибки были в мутантах:

| Мутант | Ошибка | Какой тест ловит |
|--------|--------|------------------|
| 1 | `age <= 7` вместо `age < 7`: семилетние проходят бесплатно | возраст 7 |
| 2 | `age < 17` вместо `age < 18`: 17-летние платят 500 ₽ | возраст 17 |
| 3 | `age <= 65` вместо `age < 65`: 65-летние платят 500 ₽ | возраст 65 |
| 4 | `age <= 0` вместо `age < 0`: для новорождённых ошибка | возраст 0 |
| 5 | Нет проверки отрицательного возраста | `pytest.raises` для −1 |
| 6 | Пенсионеры платят 200 ₽ вместо 250 ₽ | любой возраст от 65 |

Мутанты 1–4 ловятся только граничными значениями. Так устроено **мутационное
тестирование**: качество тестов оценивают по тому, сколько внесённых ошибок они
находят.

</details>

---

## Часть 3: Фикстуры, моки и покрытие

> **Теория:** [README.md — Блок 3](../README.md#блок-3-фикстуры-моки-и-покрытие-10-мин) | **Примеры:** [`examples/04_fixtures_coverage/`](../examples/04_fixtures_coverage/), [`examples/05_mocks/`](../examples/05_mocks/)

### Задание 3.1

Заготовки: [`starter/task_3_1/library.py`](starter/task_3_1/library.py) (класс, его
менять не нужно) и [`starter/task_3_1/test_library.py`](starter/task_3_1/test_library.py)
(тесты)

Класс `Library` хранит книги, которые можно брать и возвращать. В заготовке два
теста, и в обоих повторяется подготовка библиотеки с тремя книгами.

1. Вынесите подготовку библиотеки в фикстуру и используйте её в обоих тестах.
2. Измерьте покрытие:

   ```bash
   uv run pytest seminars/seminar_11_code_quality/exercises/starter/task_3_1 --cov=library --cov-report=term-missing
   ```

   ```
   Name           Stmts   Miss  Cover   Missing
   ---------------------------------------------
   .../library.py    19      6    68%   13, 19, 21, 26-28
   ```

3. Посмотрите, какие строки `library.py` не выполнялись, и допишите тесты, чтобы
   покрытие стало 100%.

<details>
<summary>Подсказка</summary>

- Фикстура — функция с декоратором `@pytest.fixture`, которая возвращает
  готовую библиотеку. Тест получает её, если указать имя фикстуры параметром.
- Непокрытые строки — это `raise` для ошибочных действий (добавить книгу ещё раз,
  взять неизвестную книгу, взять уже взятую, вернуть книгу, которую не брали)
  и успешный возврат книги. На каждую ситуацию — свой тест.
- Ошибки проверяйте через `pytest.raises(ValueError, match="...")`.

</details>

<details>
<summary>Решение</summary>

```python
import pytest

from library import Library


@pytest.fixture
def library():
    """Библиотека с тремя книгами на полке."""
    library = Library()
    library.add_book("Мастер и Маргарита")
    library.add_book("Война и мир")
    library.add_book("Евгений Онегин")
    return library


def test_available_books_sorted(library):
    assert library.available() == [
        "Война и мир",
        "Евгений Онегин",
        "Мастер и Маргарита",
    ]


def test_taken_book_is_not_available(library):
    library.take("Война и мир")
    assert "Война и мир" not in library.available()


def test_add_existing_book_raises(library):
    with pytest.raises(ValueError, match="уже есть"):
        library.add_book("Война и мир")


def test_take_unknown_book_raises(library):
    with pytest.raises(ValueError, match="нет в библиотеке"):
        library.take("Идиот")


def test_take_book_twice_raises(library):
    library.take("Война и мир")
    with pytest.raises(ValueError, match="уже взяли"):
        library.take("Война и мир")


def test_returned_book_is_available(library):
    library.take("Война и мир")
    library.give_back("Война и мир")
    assert "Война и мир" in library.available()


def test_give_back_not_taken_book_raises(library):
    with pytest.raises(ValueError, match="не брали"):
        library.give_back("Война и мир")
```

Каждый тест получает новую библиотеку из фикстуры, поэтому книга, взятая в одном
тесте, в другом снова стоит на полке.

</details>

### Задание 3.2

Заготовки: [`starter/task_3_2/currency.py`](starter/task_3_2/currency.py) (модуль,
его менять не нужно) и [`starter/task_3_2/test_currency.py`](starter/task_3_2/test_currency.py)
(тесты)

Функция `convert(amount, code)` переводит сумму из валюты в рубли. Курс она
получает функцией `get_rate(code)`, которая обращается к сайту ЦБ — как в
[задании 3.3 семинара 10](../../seminar_10_networking_sockets/exercises/networking_practice.md#задание-33).
Тест с настоящим запросом медленный, падает без интернета, а курс меняется
каждый день — заранее неизвестно, с чем сравнивать результат.

Допишите два теста, подменив в них `get_rate` мок-объектом:

1. Если доллар стоит 90 рублей, то 100 долларов — это 9000 рублей. Курс при этом
   запросили ровно один раз и именно для `"USD"`.
2. Для суммы −5 функция бросает исключение, а курс при этом не запрашивается.

```bash
uv run pytest seminars/seminar_11_code_quality/exercises/starter/task_3_2
```

Тесты должны проходить и без интернета: отключите Wi-Fi и проверьте.

<details>
<summary>Подсказка</summary>

- `mocker.patch("модуль.функция", return_value=...)` возвращает мок — сохраните
  его в переменную, чтобы потом проверить вызовы.
- `convert` ищет `get_rate` в модуле `currency`, поэтому подменять нужно
  `"currency.get_rate"`.
- Вызовы мока проверяют методы `assert_called_once_with(...)` и
  `assert_not_called()`.

</details>

<details>
<summary>Решение</summary>

```python
import pytest

from currency import convert


def test_convert_dollars_to_rubles(mocker):
    mock_rate = mocker.patch("currency.get_rate", return_value=90.0)
    assert convert(100, "USD") == 9000
    mock_rate.assert_called_once_with("USD")


def test_negative_amount_raises(mocker):
    mock_rate = mocker.patch("currency.get_rate", return_value=90.0)
    with pytest.raises(ValueError):
        convert(-5, "USD")
    mock_rate.assert_not_called()
```

Второй тест проверяет не только исключение, но и то, что `convert` проверяет сумму
**до** запроса в интернет — лишних запросов не бывает.

</details>

---

## Для самостоятельной работы

Задачи для тех, кто хочет потренироваться ещё. Сдавать их не нужно.

### Задание 4.1. Свой проект с инструментами качества

Теория: [README.md — Инструменты в своём проекте](../README.md#инструменты-в-своём-проекте)

Создайте **вне репозитория курса** новый проект `museum` через `uv init` и добавьте
в него ruff, ty, pytest, pytest-mock и pytest-cov как dev-зависимости. Скопируйте
туда `ticket.py` и свой `test_ticket.py` из задания 2.2. Запустите в проекте
линтер, форматтер, проверку типов, тесты и измерьте покрытие. Посмотрите, что
появилось в `pyproject.toml`.

<details>
<summary>Решение</summary>

```bash
cd ~                       # любая папка вне репозитория курса
uv init museum
cd museum
uv add --dev ruff ty pytest pytest-mock pytest-cov

# скопируйте сюда ticket.py и test_ticket.py

uv run ruff check --fix .
uv run ruff format .
uv run ty check
uv run pytest
uv run pytest --cov=ticket --cov-report=term-missing
```

В `pyproject.toml` появится группа dev-зависимостей:

```toml
[dependency-groups]
dev = [
    "pytest>=...",
    "pytest-cov>=...",
    "pytest-mock>=...",
    "ruff>=...",
    "ty>=...",
]
```

`uv sync` ставит эту группу по умолчанию. Пользователю программы она не нужна:
при сборке пакета dev-зависимости в него не попадают.

</details>

### Задание 4.2. Таблица принятия решений

Теория: [README.md — Таблицы принятия решений](../README.md#таблицы-принятия-решений)

Напишите в файле `insurance.py` функцию `insurance_price(age, had_accident)` —
цену страховки автомобиля на год по таблице:

| Условие | Правило 1 | Правило 2 | Правило 3 | Правило 4 |
|---------|-----------|-----------|-----------|-----------|
| Водителю меньше 25 лет | нет | да | нет | да |
| Была авария за последний год | нет | нет | да | да |
| **Результат** | 10 000 ₽ | 15 000 ₽ | 20 000 ₽ | исключение `InsuranceDeniedError` |

Если водителю меньше 18 лет, функция бросает `ValueError`. Класс
`InsuranceDeniedError` объявите сами, как на
[семинаре 8](../../seminar_08_error_handling/README.md#блок-3-собственные-исключения-10-мин).
Напишите тесты в `test_insurance.py`: по тесту на каждое правило таблицы и тесты
граничных значений возраста.

<details>
<summary>Решение</summary>

```python
# insurance.py


class InsuranceDeniedError(Exception):
    """Страховая компания отказывает в страховке."""


def insurance_price(age: int, had_accident: bool) -> int:
    """Цена страховки автомобиля на год в рублях."""
    if age < 18:
        raise ValueError("Водителю должно быть не меньше 18 лет")
    is_young = age < 25
    if is_young and had_accident:
        raise InsuranceDeniedError("В страховке отказано")
    if had_accident:
        return 20_000
    if is_young:
        return 15_000
    return 10_000
```

```python
# test_insurance.py
import pytest

from insurance import InsuranceDeniedError, insurance_price


@pytest.mark.parametrize(
    ("age", "had_accident", "price"),
    [
        (40, False, 10_000),  # правило 1
        (20, False, 15_000),  # правило 2
        (40, True, 20_000),  # правило 3
        (18, False, 15_000),  # граница: самый молодой водитель
        (24, False, 15_000),  # граница: ещё молодой
        (25, False, 10_000),  # граница: уже не молодой
        (25, True, 20_000),  # граница для правила 3
    ],
)
def test_insurance_price(age, had_accident, price):
    assert insurance_price(age, had_accident) == price


@pytest.mark.parametrize("age", [18, 24])
def test_young_driver_with_accident_is_denied(age):
    with pytest.raises(InsuranceDeniedError):
        insurance_price(age, had_accident=True)


def test_driver_under_18_raises():
    with pytest.raises(ValueError):
        insurance_price(17, had_accident=False)
```

</details>

### Задание 4.3. Тесты для калькулятора

Напишите тесты для функции `calculate` из
[задания 2.3 семинара 10](../../seminar_10_networking_sockets/exercises/networking_practice.md#задание-23).
Скопируйте её вместе с классом `UnknownOperationError` в файл `calculator.py`:

```python
class UnknownOperationError(Exception):
    """Знак операции не из списка + - * /."""


def calculate(expression):
    """Вычислить выражение вида «2 + 3»."""
    left, operation, right = expression.split()  # не три части — ValueError
    a = float(left)  # не число — ValueError
    b = float(right)
    if operation == "+":
        return a + b
    if operation == "-":
        return a - b
    if operation == "*":
        return a * b
    if operation == "/":
        return a / b  # деление на ноль — ZeroDivisionError
    raise UnknownOperationError(operation)
```

Проверьте все четыре операции, отрицательные и дробные числа, деление на ноль,
неизвестную операцию и неправильный формат выражения. Добейтесь 100% покрытия.

<details>
<summary>Решение</summary>

```python
import pytest

from calculator import UnknownOperationError, calculate


@pytest.mark.parametrize(
    ("expression", "result"),
    [
        ("2 + 3", 5),
        ("2 - 3", -1),
        ("2 * 3", 6),
        ("7 / 2", 3.5),
        ("-1.5 + 1", -0.5),
    ],
)
def test_calculate(expression, result):
    assert calculate(expression) == result


def test_division_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        calculate("1 / 0")


def test_unknown_operation_raises():
    with pytest.raises(UnknownOperationError, match=r"\^"):
        calculate("2 ^ 3")


@pytest.mark.parametrize("expression", ["два + три", "2 +", "2 + 3 + 4", ""])
def test_wrong_format_raises(expression):
    with pytest.raises(ValueError):
        calculate(expression)
```

В `match` передаётся регулярное выражение, а `^` в нём — специальный символ,
поэтому он экранирован: `r"\^"`.

</details>

### Задание 4.4. Курс валют без интернета

Теория: [README.md — Подмена метода класса](../README.md#подмена-метода-класса)

В задании 3.2 мы подменяли `get_rate` целиком, и её код остался непроверенным.
Напишите тесты для самой `get_rate` из
[`starter/task_3_2/currency.py`](starter/task_3_2/currency.py), подменив
`httpx.get`:

1. Ответ сервера содержит курс японской иены: `Value` = 55.0 за `Nominal` = 100
   иен. Функция возвращает 0.55 и делает ровно один запрос.
2. Если сети нет (`httpx.get` бросает `httpx.ConnectError`), исключение доходит
   до вызывающего кода.

<details>
<summary>Подсказка</summary>

- `get_rate` вызывает `httpx.get` из модуля `currency`, поэтому подменять нужно
  `"currency.httpx.get"`.
- Ответ сервера тоже можно заменить моком: `response = mocker.Mock()`. Метод
  `response.json()` вернёт то, что записано в `response.json.return_value`.
  `raise_for_status()` у мока просто ничего не делает.
- Чтобы мок бросил исключение, передайте его в `side_effect`.

</details>

<details>
<summary>Решение</summary>

```python
import httpx
import pytest

from currency import URL, get_rate


def test_get_rate_divides_by_nominal(mocker):
    response = mocker.Mock()
    response.json.return_value = {"Valute": {"JPY": {"Value": 55.0, "Nominal": 100}}}
    mock_get = mocker.patch("currency.httpx.get", return_value=response)
    assert get_rate("JPY") == 0.55
    mock_get.assert_called_once_with(URL, timeout=5)


def test_get_rate_without_network(mocker):
    mocker.patch("currency.httpx.get", side_effect=httpx.ConnectError("нет сети"))
    with pytest.raises(httpx.ConnectError):
        get_rate("USD")
```

</details>
