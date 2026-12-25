"""Discount."""
from rental import constants as const


class Discount:
    def __init__(self, name: str, percent: float, min_days: int = const.MIN_RENTAL_DAYS) -> None:
        self._name = name
        self._percent = percent
        self._min_days = min_days

    @property
    def name(self) -> str:
        return self._name

    @property
    def percent(self) -> float:
        return self._percent

    @property
    def min_days(self) -> int:
        return self._min_days

    def applies_to(self, days: int) -> bool:
        return days >= self._min_days

    def apply(self, amount: float, days: int) -> float:
        if not self.applies_to(days):
            return amount
        return round(amount * (1 - self._percent / const.PERCENT_BASE), const.ROUNDING_DIGITS)
