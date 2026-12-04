"""Блок 3: корзина интернет-магазина. Тесты к модулю — в test_cart.py."""

PROMO_CODES = {"SALE10": 0.1, "SALE25": 0.25}


class Cart:
    """Корзина: товары, их цены и количество."""

    def __init__(self) -> None:
        self.items: dict[str, tuple[float, int]] = {}
        self.discount = 0.0

    def add(self, name: str, price: float, quantity: int = 1) -> None:
        """Положить товар в корзину. Повторный товар увеличивает количество."""
        if quantity <= 0:
            raise ValueError("Количество должно быть положительным")
        if name in self.items:
            old_price, old_quantity = self.items[name]
            self.items[name] = (old_price, old_quantity + quantity)
        else:
            self.items[name] = (price, quantity)

    def remove(self, name: str) -> None:
        """Убрать товар из корзины целиком."""
        if name not in self.items:
            raise KeyError(f"Товара «{name}» нет в корзине")
        del self.items[name]

    def apply_promo(self, code: str) -> None:
        """Применить промокод на скидку."""
        if code not in PROMO_CODES:
            raise ValueError(f"Промокод {code} не существует")
        self.discount = PROMO_CODES[code]

    def total(self) -> float:
        """Сумма к оплате с учётом скидки, округлённая до копеек."""
        total = sum(price * quantity for price, quantity in self.items.values())
        return round(total * (1 - self.discount), 2)
