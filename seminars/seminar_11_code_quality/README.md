# Семинар 11: Контроль качества программного кода

**Модуль:** 1 — Основы программирования на Python  
**Дата:** 07.12.2026, 18:40–20:10  
**Презентация:** [ссылка](https://docs.google.com/presentation/d/1MWxYi_eaSobRYI3iq5uCoaRMywyR-M9Oa3tStlGicMg/edit?usp=sharing)

---

## Цели семинара

После этого семинара вы сможете:

- Объяснить, чем отличаются QA, QC и тестирование и зачем нужны автоматические
  тесты
- Проверять код линтером и форматтером ruff и исправлять его замечания
- Находить ошибки типов до запуска программы с помощью ty
- Подбирать данные для тестов: классы эквивалентности и граничные значения
- Писать тесты на pytest, в том числе тесты на исключения
- Готовить данные для тестов фикстурами и подменять медленные зависимости
  мок-объектами
- Измерять, какую часть кода выполняют тесты (покрытие)

---

## Подготовка

Все команды выполняются из **корня репозитория курса**. Инструменты этого
семинара — ruff, ty, pytest и плагины pytest-mock и pytest-cov — записаны
в `pyproject.toml` как dev-зависимости. Обычный `uv sync` их не ставит, нужен
флаг `--all-extras`:

```bash
uv sync --all-extras
```

> Как uv создаёт окружение по `pyproject.toml` и `uv.lock`, разбирали на
> [семинаре 9](../seminar_09_packages_venv_git/README.md#что-передавать-другим).

Инструменты запускаются через `uv run`:

```bash
# Линтер и форматтер
uv run ruff check seminars/seminar_11_code_quality/examples/01_messy_code.py

# Проверка типов
uv run ty check seminars/seminar_11_code_quality/examples/02_type_errors.py

# Тесты из одной папки
uv run pytest seminars/seminar_11_code_quality/examples/03_pytest_basics
```

> **Совет:** путь к файлу можно не набирать целиком — в терминале нажмите Tab после
> первых букв имени папки, и оболочка допишет его сама.

---

## План семинара

После каждого блока теории — 15 минут на упражнения из файла
[`exercises/code_quality_practice.md`](exercises/code_quality_practice.md).

| Время | Тема | Практика |
|-------|------|----------|
| 5 мин | Организационное и [вступление: зачем проверять код](#вступление-зачем-проверять-код) | — |
| 10 мин | Блок 1: Статический анализ: ruff и ty | — |
| 15 мин | Практика | → Упражнения: Часть 1 |
| 10 мин | Блок 2: Тесты на pytest | — |
| 15 мин | Практика | → Упражнения: Часть 2 |
| 10 мин | Блок 3: Фикстуры, моки и покрытие | — |
| 15 мин | Практика | → Упражнения: Часть 3 |

> **Примечание:** в таблице 80 минут, оставшиеся ~10 минут — на вопросы и разбор задач.
> Виды тестирования, таблицы принятия решений, подмена методов класса, HTML-отчёт
> о покрытии, doctest и настройка инструментов в своём проекте вынесены в раздел
> [«Темы лекции, которые мы не разбираем на занятии»](#темы-лекции-которые-мы-не-разбираем-на-занятии).
> Руководство по стилю PEP 8 — в [дополнительных материалах](#дополнительные-материалы).

---

## Вступление: зачем проверять код

За качество программы отвечают три связанных процесса:

| Процесс | Вопрос | Что делают |
|---------|--------|------------|
| **QA** (Quality Assurance, обеспечение качества) | Как организовать работу, чтобы ошибок было меньше? | Требования, стандарты кода, оценка рисков |
| **QC** (Quality Control, контроль качества) | Готов ли продукт к выпуску? | Анализ результатов проверок, решение о релизе |
| **Тестирование** | Работает ли программа так, как должна? | Запуск программы на подобранных данных |

Сегодня программы обновляют часто — иногда несколько раз в день. Перед каждым
обновлением сервер **CI/CD** (Continuous Integration / Continuous Delivery)
автоматически запускает проверки кода и тесты. Опечатка вроде `>=` вместо `>`
легко проходит мимо человека, но не мимо теста, который проверяет именно это
граничное значение.

Проверки бывают двух видов:

- **Статические** — код анализируют **без запуска**: линтер ищет подозрительные
  места, проверка типов ищет несовместимые типы. Это Блок 1.
- **Динамические** — программу **запускают** и сравнивают результат с ожидаемым.
  Это тесты, Блоки 2 и 3.

Сколько писать тестов каждого вида, показывает **пирамида тестирования**:

```
              ┌──────┐
              │  UI  │
          ┌───┴──────┴───┐
          │Интеграционные│
      ┌───┴──────────────┴───┐
      │       Модульные      │
      └──────────────────────┘
```

- **Модульные** (unit) проверяют одну функцию или класс. Они быстрые, их больше
  всего.
- **Интеграционные** проверяют, как части программы работают вместе.
- **UI-тесты** проверяют программу целиком, как пользователь. Они медленные,
  их меньше всего.

Обратная картина — много медленных ручных и UI-тестов и почти нет модульных —
называется **«рожок мороженого»**. Такие проверки идут долго, а найденную ошибку
трудно локализовать. На семинаре мы пишем модульные тесты.

---

## Блок 1: Статический анализ: ruff и ty (10 мин)

### Линтер и форматтер

- **Линтер** ищет в коде вероятные ошибки и нарушения стиля: неиспользуемые
  импорты и переменные, сравнение с `None` через `==`, `except` без типа исключения.
- **Форматтер** приводит оформление к единому виду: пробелы, отступы, переносы
  строк, кавычки.

**Ruff** — это и линтер, и форматтер. Многие его правила основаны на руководстве
по стилю **PEP 8** (ссылка — в [дополнительных материалах](#дополнительные-материалы)).

### ruff check

Файл [`examples/01_messy_code.py`](examples/01_messy_code.py) работает, но написан
неаккуратно. Флаг `--output-format concise` выводит по одной строке на замечание:

```bash
uv run ruff check --output-format concise seminars/seminar_11_code_quality/examples/01_messy_code.py
```

```
...01_messy_code.py:21:1: E401 [*] Multiple imports on one line
...01_messy_code.py:21:1: I001 [*] Import block is un-sorted or un-formatted
...01_messy_code.py:21:8: F401 [*] `math` imported but unused
...01_messy_code.py:21:14: F401 [*] `random` imported but unused
...01_messy_code.py:26:24: E701 Multiple statements on one line (colon)
...01_messy_code.py:27:20: E711 Comparison to `None` should be `cond is None`
...01_messy_code.py:29:5: F841 Local variable `result` is assigned to but never used
...01_messy_code.py:36:5: E722 Do not use bare `except`
...01_messy_code.py:37:15: F541 [*] f-string without any placeholders
Found 9 errors.
[*] 5 fixable with the `--fix` option (2 hidden fixes can be enabled with the `--unsafe-fixes` option).
```

Каждая строка: **файл:строка:столбец**, **код правила** и описание. Отметка `[*]`
значит, что ruff может исправить это сам. Буква в коде показывает группу правил:

| Префикс | Группа | Что проверяет |
|---------|--------|---------------|
| `E`, `W` | pycodestyle | Стиль по PEP 8 |
| `F` | Pyflakes | Вероятные ошибки: неиспользуемые импорты и переменные |
| `I` | isort | Порядок импортов |
| `B` | flake8-bugbear | Частые ошибки, например изменяемое значение по умолчанию |
| `UP` | pyupgrade | Устаревший синтаксис |
| `SIM` | flake8-simplify | Код, который можно упростить |

Подробное объяснение правила с примерами выводит `uv run ruff rule <код>`,
например `uv run ruff rule E711`.

### Автоисправление и форматирование

```bash
uv run ruff check --fix <файл>   # исправить то, что отмечено [*]
uv run ruff format <файл>        # отформатировать файл
```

Остальное исправляют вручную. Так выглядит функция из примера до и после:

<!-- fmt: off -->
```python
# До: E701, E711, F841 и пробелы не по PEP 8
def total_price(prices, discount = None):
    total=0
    for price in prices: total+=price
    if discount == None:
        return total
    result = total * (1 - discount)
    return total * (1 - discount)


# После
def total_price(prices, discount=None):
    total = 0
    for price in prices:
        total += price
    if discount is None:
        return total
    return total * (1 - discount)
```
<!-- fmt: on -->

> Файлы с намеренными ошибками этого семинара исключены из проверки всего проекта
> (`extend-exclude` в `pyproject.toml`), поэтому `uv run ruff check --fix .` их не
> исправит. Если путь к файлу передан явно, ruff проверяет его как обычно.

### Настройки в pyproject.toml

Какие группы правил включены, записывают в `pyproject.toml`. Так настроен
репозиторий курса:

```toml
[tool.ruff]
line-length = 88

[tool.ruff.lint]
select = ["E", "W", "F", "I", "B", "C4", "UP", "SIM"]
```

Если замечание в конкретной строке нужно оставить, его отключают комментарием
`# noqa` **с кодом правила**:

```python
import pytest  # noqa: F401 — импорт понадобится позже
```

### Проверка типов: ty

Аннотации типов мы видели на
[семинаре 6](../seminar_06_inheritance/README.md#аннотации-типов-и-import). Python
их не проверяет, а **ty** проверяет — без запуска программы:

```python
def get_discount(code: str) -> float | None:
    """Скидка по промокоду или None, если такого промокода нет."""
    return PROMO_CODES.get(code)


def apply_discount(price: float, discount: float) -> float:
    return round(price * (1 - discount), 2)


print(apply_discount(1000, get_discount(code)))  # а если промокода нет?
print(apply_discount(input("Цена: "), 0.1))  # input() возвращает str
```

```bash
uv run ty check --output-format concise seminars/seminar_11_code_quality/examples/02_type_errors.py
```

```
...02_type_errors.py:29:12: error[unsupported-operator] Operator `+` is not supported between objects of type `Literal["Итого: "]` and `float`
...02_type_errors.py:35:28: error[invalid-argument-type] Argument to function `apply_discount` is incorrect: Expected `float`, found `float | None`
...02_type_errors.py:38:22: error[invalid-argument-type] Argument to function `apply_discount` is incorrect: Expected `float`, found `str`
Found 3 diagnostics
```

Программа упала бы на первой же из этих ошибок, а ошибка с `None` проявилась бы
только при неверном промокоде. ty показывает все три сразу. Чем подробнее
аннотации, тем больше ty может проверить: вызовы функции без аннотаций он почти
не проверяет.

> В лекции для тех же задач используются pylint и mypy. Ruff и ty решают те же
> задачи и работают быстрее, поэтому в репозитории курса используются они.

> **Подробнее:** см. файлы [`examples/01_messy_code.py`](examples/01_messy_code.py)
> и [`examples/02_type_errors.py`](examples/02_type_errors.py)

### Практика

Перейдите к разделу **Часть 1: Статический анализ: ruff и ty** в файле
[`exercises/code_quality_practice.md`](exercises/code_quality_practice.md#часть-1-статический-анализ-ruff-и-ty).

---

## Блок 2: Тесты на pytest (10 мин)

### Какие значения проверять

Проверить все возможные входные данные нельзя, поэтому их выбирают по правилам
**тест-дизайна**. Пример: оценка фильма — целое число от 1 до 10.

- **Классы эквивалентности.** Значения, на которых программа ведёт себя одинаково,
  объединяют в класс и проверяют по одному значению из каждого. Классов здесь два:
  внутри диапазона (например, 5) и вне его (например, 15).
- **Граничные значения.** Ошибки чаще всего прячутся на границах классов: `<`
  вместо `<=`, `>=` вместо `>`. Проверяют саму границу и соседнее значение
  по другую сторону: 1 и 0, 10 и 11.

### Первый тест

[`examples/03_pytest_basics/rating.py`](examples/03_pytest_basics/rating.py):

```python
def is_valid_rating(rating: int) -> bool:
    return 1 <= rating <= 10
```

Тесты лежат рядом, в
[`test_rating.py`](examples/03_pytest_basics/test_rating.py):

```python
from rating import is_valid_rating


def test_rating_inside_range_is_valid():
    assert is_valid_rating(5)


def test_zero_rating_is_invalid():
    assert not is_valid_rating(0)
```

Правила pytest:

- Файл с тестами называется `test_*.py`, функция-тест — `test_*`. pytest находит
  их сам.
- Проверка — обычный `assert` из
  [семинара 8](../seminar_08_error_handling/README.md#инструкция-assert). Если
  условие ложно, тест падает.
- Имя теста описывает проверяемое поведение: по имени упавшего теста должно быть
  понятно, что сломалось.

```bash
uv run pytest seminars/seminar_11_code_quality/examples/03_pytest_basics
```

```
...test_rating.py::test_rating_inside_range_is_valid PASSED        [  7%]
...test_rating.py::test_rating_above_range_is_invalid PASSED       [ 15%]
...
============================== 13 passed in 0.03s ==============================
```

### Когда тест падает

Заменим в `rating.py` `rating <= 10` на `rating < 10` — типичную ошибку на границе:

```
...test_rating.py::test_highest_rating_is_valid FAILED             [ 30%]
...
_________________________ test_highest_rating_is_valid _________________________
seminars/.../test_rating.py:38: in test_highest_rating_is_valid
    assert is_valid_rating(10)
E   assert False
E    +  where False = is_valid_rating(10)
...
========================= 2 failed, 11 passed in 0.03s =========================
```

pytest показывает имя теста, строку с `assert` и значения: `is_valid_rating(10)`
вернула `False`. Ошибку нашли тесты граничного значения 10, а тесты со значениями
5 и 15 её не заметили.

### Проверка исключений

`pytest.raises` проверяет, что код внутри `with` бросает исключение. Тест падает,
если исключения не было. Параметр `match` проверяет текст сообщения:

```python
import pytest

from rating import parse_rating


def test_parse_rating_out_of_range_raises():
    with pytest.raises(ValueError, match="от 1 до 10"):
        parse_rating("11")
```

### Параметризация

Если тесты отличаются только данными, их записывают одним тестом с таблицей
значений. pytest запустит его отдельно для каждой строки:

```python
@pytest.mark.parametrize(
    ("rating", "expected"),
    [
        (0, False),
        (1, True),
        (10, True),
        (11, False),
    ],
)
def test_rating_boundaries(rating, expected):
    assert is_valid_rating(rating) == expected
```

> **Каким должен быть тест:** один тест — одна проверяемая ситуация; тесты не
> зависят друг от друга и от порядка запуска; кроме обычных значений, проверяются
> границы, пустые данные и ошибочный ввод.

> **Подробнее:** см. папку [`examples/03_pytest_basics/`](examples/03_pytest_basics/)

### Практика

Перейдите к разделу **Часть 2: Тесты на pytest** в файле
[`exercises/code_quality_practice.md`](exercises/code_quality_practice.md#часть-2-тесты-на-pytest).

---

## Блок 3: Фикстуры, моки и покрытие (10 мин)

### Фикстуры

Если нескольким тестам нужны одинаковые данные, их подготовку выносят в
**фикстуру** — функцию с декоратором `@pytest.fixture`. Тест получает результат
фикстуры, если указать её имя среди параметров:

```python
import pytest

from cart import Cart


@pytest.fixture
def cart():
    """Корзина с двумя товарами на 1000 ₽."""
    cart = Cart()
    cart.add("книга", 600)
    cart.add("ручка", 100, quantity=4)
    return cart


def test_cart_total(cart):
    assert cart.total() == 1000


def test_remove_item(cart):
    cart.remove("книга")
    assert cart.total() == 400
```

pytest вызывает фикстуру **заново для каждого теста**: изменения корзины в одном
тесте не влияют на другой.

### Мок-объекты

Функция из [`examples/05_mocks/lucky.py`](examples/05_mocks/lucky.py) обращается
к медленной и случайной зависимости:

```python
def get_lucky_number() -> int:
    time.sleep(2)  # «долгий запрос» к базе данных или сервису
    return random.randint(1, 10)


def play(guess: int) -> str:
    lucky_number = get_lucky_number()
    if guess == lucky_number:
        return "Угадали!"
    return f"Не угадали, было {lucky_number}"
```

Тест `play` ждал бы 2 секунды и не знал бы заранее, какое число выпадет.
**Мок-объект** (mock) — подставной объект, который на время теста заменяет
настоящий и возвращает заданное значение. В pytest-mock подменой занимается
фикстура `mocker`:

```python
def test_play_correct_guess(mocker):
    mocker.patch("lucky.get_lucky_number", return_value=5)
    assert play(5) == "Угадали!"


def test_play_asks_lucky_number_once(mocker):
    mock_lucky = mocker.patch("lucky.get_lucky_number", return_value=5)
    play(7)
    mock_lucky.assert_called_once()
```

- В `mocker.patch` передают строку **«модуль.имя»** — где функция используется.
- После теста pytest-mock возвращает настоящую функцию.
- Мок запоминает свои вызовы, и их можно проверить:

| Проверка | Что проверяет |
|----------|---------------|
| `mock.assert_called_once()` | Мок вызвали ровно один раз |
| `mock.assert_called_once_with("USD")` | ...и именно с такими аргументами |
| `mock.assert_not_called()` | Мок не вызывали |

> **Слабый тест.** Если мок возвращает 5, проверка «число — от 1 до 10» пройдёт,
> даже если код использует число неправильно. Проверяйте точное значение, которое
> следует из подставленных данных (`== 5`), и вызовы мока.

### Покрытие кода

**Покрытие** (coverage) показывает, какие строки кода выполнялись во время тестов.
Его измеряет плагин pytest-cov:

```bash
uv run pytest seminars/seminar_11_code_quality/examples/04_fixtures_coverage --cov=cart --cov-report=term-missing
```

```
Name                       Stmts   Miss  Cover   Missing
--------------------------------------------------------
.../cart.py                   23      3    87%   16, 26, 32
--------------------------------------------------------
TOTAL                         23      3    87%
```

- `--cov=cart` — какой модуль измерять.
- `--cov-report=term-missing` — вывести номера непокрытых строк (`Missing`).

Здесь не проверены три `raise`: ни один тест не передавал неверных данных.

Покрытие показывает, какой код **не проверен** совсем. Но 100% не значит, что
ошибок нет: строка могла выполниться на неудачных данных. В задании 2.2 тесты
по одному значению из каждого класса эквивалентности покрывают функцию на 100%,
но ловят только 2 ошибки из 6.

> **Подробнее:** см. папки [`examples/04_fixtures_coverage/`](examples/04_fixtures_coverage/)
> и [`examples/05_mocks/`](examples/05_mocks/)

### Практика

Перейдите к разделу **Часть 3: Фикстуры, моки и покрытие** в файле
[`exercises/code_quality_practice.md`](exercises/code_quality_practice.md#часть-3-фикстуры-моки-и-покрытие).

---

## Темы лекции, которые мы не разбираем на занятии

Короткая теория для самостоятельного чтения. Задачи — в разделе
[«Для самостоятельной работы»](exercises/code_quality_practice.md#для-самостоятельной-работы).

### Виды тестирования

| Признак | Виды |
|---------|------|
| Кто выполняет | **Ручное** (тестировщик) и **автоматическое** (программа-тест) |
| Запускается ли код | **Статическое** (анализ кода, ревью) и **динамическое** (запуск программы) |
| Что проверяется | **Функциональное** — что делает программа; **нефункциональное** — как: скорость, нагрузка, удобство, безопасность |

Функциональные тесты делятся по размеру проверяемой части: **модульные**
проверяют одну функцию или класс, **интеграционные** — совместную работу
нескольких частей (например, программы и базы данных).

### Таблицы принятия решений

Если результат зависит от **сочетания** нескольких условий, все сочетания
выписывают в таблицу — каждый столбец становится тестом. Пример: цена страховки
автомобиля.

| Условие | Правило 1 | Правило 2 | Правило 3 | Правило 4 |
|---------|-----------|-----------|-----------|-----------|
| Водителю меньше 25 лет | нет | да | нет | да |
| Была авария за последний год | нет | нет | да | да |
| **Результат** | 10 000 ₽ | 15 000 ₽ | 20 000 ₽ | отказ |

Для двух условий получается 4 правила, для трёх — 8. Таблица показывает
сочетания, о которых легко забыть. → Задача 4.2.

### Подмена метода класса

`mocker.patch` подменяет и метод класса — строка тогда имеет вид
«модуль.Класс.метод»:

```python
def test_build_report(mocker):
    mock_get_data = mocker.patch(
        "report.DataProvider.get_data",
        return_value={"field1": "a", "field2": "b"},
    )
    assert build_report(DataProvider()) == "a / b"
    mock_get_data.assert_called_once()
```

Мок может не только вернуть значение, но и бросить исключение:
`mocker.patch("currency.httpx.get", side_effect=httpx.ConnectError("нет сети"))`.
Так проверяют, как программа справляется с ошибками сети, не отключая сеть.
→ Задача 4.4.

pytest-mock — надстройка над модулем `unittest.mock` из стандартной библиотеки:
объекты-моки и методы `assert_called_once()` у них общие. В pytest есть и своя
встроенная фикстура `monkeypatch`, которая подменяет атрибуты и переменные
окружения.

Пример — [`examples/05_mocks/report.py`](examples/05_mocks/report.py) и
[`test_report.py`](examples/05_mocks/test_report.py).

### HTML-отчёт о покрытии и pragma: no cover

Отчёт с подсветкой непокрытых строк создаёт `--cov-report=html`:

```bash
uv run pytest seminars/seminar_11_code_quality/examples/04_fixtures_coverage --cov=cart --cov-report=html
```

Откройте в браузере файл `htmlcov/index.html` (папка `htmlcov` создаётся в текущей
папке; другое имя задаётся так: `--cov-report=html:coverage_report`).

Код, который не нужно учитывать, помечают комментарием `# pragma: no cover`.
Комментарий на строке с `if`, `def` или `class` исключает **весь блок** под ней,
на обычной строке — только эту строку:

```python
if __name__ == "__main__":  # pragma: no cover — исключён весь блок
    main()
```

100% покрытия — не обязательная цель: тесты для каждой строки запуска или вывода
стоят больше, чем дают. Важнее покрыть логику и ошибочные сценарии.

### doctest

Модуль `doctest` из стандартной библиотеки находит в докстрингах примеры в виде
сеанса интерпретатора и проверяет, что результат совпадает:

```python
def square(x):
    """
    >>> square(3)
    9
    """
    return x * x


if __name__ == "__main__":
    import doctest

    doctest.testmod()
```

Такие примеры заодно служат документацией. Для полноценных тестов удобнее pytest:
в нём есть фикстуры, моки, параметризация и подробный отчёт об ошибках.

### Инструменты в своём проекте

В репозитории курса всё уже настроено. В новом проекте инструменты добавляют
как dev-зависимости — они нужны разработчику, но не пользователю программы:

```bash
uv init my_project
cd my_project
uv add --dev ruff ty pytest pytest-mock pytest-cov

uv run ruff check .
uv run ruff format .
uv run ty check
uv run pytest
```

→ Задача 4.1.

---

## Итоги семинара

- Разобрались, чем отличаются QA, QC и тестирование и почему модульных тестов
  должно быть больше всего
- Проверили код линтером ruff, исправили замечания и отформатировали файл
- Нашли ошибки типов с помощью ty без запуска программы
- Подбирали данные для тестов по классам эквивалентности и граничным значениям
- Писали тесты на pytest: `assert`, `pytest.raises`, параметризация
- Готовили данные фикстурами, подменяли зависимости моками и измеряли покрытие

---

## Файлы семинара

| Файл | Описание |
|------|----------|
| [`README.md`](README.md) | Этот файл — основной материал семинара |
| [`examples/01_messy_code.py`](examples/01_messy_code.py) | Код с замечаниями для ruff |
| [`examples/02_type_errors.py`](examples/02_type_errors.py) | Ошибки типов для ty |
| [`examples/03_pytest_basics/`](examples/03_pytest_basics/) | Первые тесты: `assert`, `pytest.raises`, параметризация |
| [`examples/04_fixtures_coverage/`](examples/04_fixtures_coverage/) | Фикстуры и покрытие кода |
| [`examples/05_mocks/`](examples/05_mocks/) | Мок-объекты: подмена функции и метода класса |
| [`exercises/code_quality_practice.md`](exercises/code_quality_practice.md) | Задания с подсказками и решениями |
| [`exercises/starter/`](exercises/starter/) | Заготовки файлов для задач |

---

## Дополнительные материалы

- [PEP 8 — руководство по стилю кода на Python](https://peps.python.org/pep-0008/):
  отступы, длина строк, пробелы, имена переменных, функций и классов. Большую
  часть этих правил проверяет и исправляет ruff
- [Real Python: How to Write Beautiful Python Code With PEP 8](https://realpython.com/python-pep8/) —
  разбор PEP 8 с примерами
- [Документация ruff: список правил](https://docs.astral.sh/ruff/rules/)
- [Документация ty](https://docs.astral.sh/ty/)
- [Документация pytest: первые шаги](https://docs.pytest.org/en/stable/getting-started.html)
- [Документация pytest: фикстуры](https://docs.pytest.org/en/stable/how-to/fixtures.html)
- [Документация pytest: параметризация](https://docs.pytest.org/en/stable/how-to/parametrize.html)
- [Документация pytest-mock](https://pytest-mock.readthedocs.io/)
- [Документация: модуль `unittest.mock`](https://docs.python.org/3/library/unittest.mock.html)
- [Документация pytest-cov](https://pytest-cov.readthedocs.io/)
- [Документация: модуль `doctest`](https://docs.python.org/3/library/doctest.html)
- [Martin Fowler: The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html)
- [mutmut — мутационное тестирование на Python](https://github.com/boxed/mutmut):
  инструмент сам создаёт мутантов, как в задаче 2.2
