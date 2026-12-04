"""Задание 3.1. Класс, который нужно протестировать (его менять не нужно)."""


class Library:
    """Библиотека: книги можно брать и возвращать."""

    def __init__(self) -> None:
        self.books: dict[str, bool] = {}  # название → стоит ли книга на полке

    def add_book(self, title: str) -> None:
        """Добавить новую книгу на полку."""
        if title in self.books:
            raise ValueError(f"Книга «{title}» уже есть в библиотеке")
        self.books[title] = True

    def take(self, title: str) -> None:
        """Взять книгу с полки."""
        if title not in self.books:
            raise ValueError(f"Книги «{title}» нет в библиотеке")
        if not self.books[title]:
            raise ValueError(f"Книгу «{title}» уже взяли")
        self.books[title] = False

    def give_back(self, title: str) -> None:
        """Вернуть взятую книгу на полку."""
        if self.books.get(title) is not False:
            raise ValueError(f"Книгу «{title}» не брали")
        self.books[title] = True

    def available(self) -> list[str]:
        """Названия книг на полке по алфавиту."""
        return sorted(title for title, on_shelf in self.books.items() if on_shelf)
