"""InvoiceLine."""
from rental import constants as const


class InvoiceLine:
    def __init__(self, description: str, unit_price: float, quantity: int = 1) -> None:
        self._description = description
        self._unit_price = unit_price
        self._quantity = quantity

    @property
    def description(self) -> str:
        return self._description

    @property
    def unit_price(self) -> float:
        return self._unit_price

    @property
    def quantity(self) -> int:
        return self._quantity

    def total(self) -> float:
        return round(self._unit_price * self._quantity, const.ROUNDING_DIGITS)
