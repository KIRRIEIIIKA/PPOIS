"""Card."""
from datetime import date
from rental import constants as const
from rental.customer import Customer
from rental.exceptions.insufficient_funds_exception import InsufficientFundsException


class Card:
    def __init__(self, number: str, holder: Customer, balance: float, expiry_date: date) -> None:
        self._number = number
        self._holder = holder
        self._balance = balance
        self._expiry_date = expiry_date

    @property
    def number(self) -> str:
        return self._number

    @property
    def holder(self) -> Customer:
        return self._holder

    @property
    def balance(self) -> float:
        return self._balance

    @property
    def expiry_date(self) -> date:
        return self._expiry_date

    def masked_number(self) -> str:
        hidden = len(self._number) - const.CARD_MASK_VISIBLE_DIGITS
        return "*" * hidden + self._number[-const.CARD_MASK_VISIBLE_DIGITS:]

    def charge(self, amount: float) -> float:
        if amount > self._balance:
            raise InsufficientFundsException(f"Card {self.masked_number()} has insufficient funds")
        self._balance -= amount
        return self._balance

    def top_up(self, amount: float) -> float:
        self._balance += amount
        return self._balance

    def is_expired(self, today: date) -> bool:
        return self._expiry_date < today
