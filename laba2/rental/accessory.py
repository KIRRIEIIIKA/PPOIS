"""Accessory."""
from rental.exceptions.item_not_available_exception import ItemNotAvailableException


class Accessory:
    def __init__(self, name: str, price: float, stock: int) -> None:
        self._name = name
        self._price = price
        self._stock = stock

    @property
    def name(self) -> str:
        return self._name

    @property
    def price(self) -> float:
        return self._price

    @property
    def stock(self) -> int:
        return self._stock

    def reserve(self, quantity: int) -> float:
        if quantity > self._stock:
            raise ItemNotAvailableException(f"Not enough {self._name} in stock")
        self._stock -= quantity
        return self._price * quantity

    def restock(self, quantity: int) -> int:
        self._stock += quantity
        return self._stock
