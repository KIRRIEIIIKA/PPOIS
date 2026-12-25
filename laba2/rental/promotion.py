"""Promotion."""
from datetime import date
from rental.discount import Discount


class Promotion:
    def __init__(self, title: str, discount: Discount, start_date: date, end_date: date) -> None:
        self._title = title
        self._discount = discount
        self._start_date = start_date
        self._end_date = end_date

    @property
    def title(self) -> str:
        return self._title

    @property
    def discount(self) -> Discount:
        return self._discount

    @property
    def start_date(self) -> date:
        return self._start_date

    @property
    def end_date(self) -> date:
        return self._end_date

    def is_active(self, today: date) -> bool:
        return self._start_date <= today <= self._end_date

    def remaining_days(self, today: date) -> int:
        return max(0, (self._end_date - today).days)
