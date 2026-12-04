"""Блок 3: мок-объекты с pytest-mock.

Запуск (из корня репозитория):

    uv run pytest seminars/seminar_11_code_quality/examples/05_mocks

Без мока тест ждал бы 2 секунды и не знал бы заранее, какое число выпадет.
Фикстура mocker из pytest-mock подменяет get_lucky_number на время теста.
"""

from lucky import get_lucky_number, play


def test_play_correct_guess(mocker):
    mocker.patch("lucky.get_lucky_number", return_value=5)
    assert play(5) == "Угадали!"


def test_play_wrong_guess(mocker):
    mocker.patch("lucky.get_lucky_number", return_value=5)
    assert play(3) == "Не угадали, было 5"


def test_play_asks_lucky_number_once(mocker):
    mock_lucky = mocker.patch("lucky.get_lucky_number", return_value=5)
    play(7)
    mock_lucky.assert_called_once()


def test_get_lucky_number_without_waiting(mocker):
    # Подменяем то, что делает функцию медленной и случайной: sleep и randint
    mock_sleep = mocker.patch("lucky.time.sleep")
    mocker.patch("lucky.random.randint", return_value=7)
    assert get_lucky_number() == 7
    mock_sleep.assert_called_once_with(2)
