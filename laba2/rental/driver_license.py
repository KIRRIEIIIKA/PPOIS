"""DriverLicense."""
from datetime import date
from rental import constants as const


class DriverLicense:
    def __init__(self, number: str, holder_name: str, expiry_date: date, category: str) -> None:
        self._number = number
        self._holder_name = holder_name
        self._expiry_date = expiry_date
        self._category = category

    @property
    def number(self) -> str:
        return self._number

    @property
    def holder_name(self) -> str:
        return self._holder_name

    @property
    def expiry_date(self) -> date:
        return self._expiry_date

    @property
    def category(self) -> str:
        return self._category

    def is_expired(self, today: date) -> bool:
        return self._expiry_date < today

    def days_until_expiry(self, today: date) -> int:
        return (self._expiry_date - today).days

    def allows(self, required_category: str) -> bool:
        return required_category in self._category

    def is_number_valid(self) -> bool:
        return len(self._number) >= const.MIN_LICENSE_NUMBER_LENGTH
