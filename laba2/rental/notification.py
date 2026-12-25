"""Notification."""
from datetime import date
from rental.customer import Customer


class Notification:
    def __init__(self, recipient: Customer, message: str, created_on: date) -> None:
        self._recipient = recipient
        self._message = message
        self._created_on = created_on

    @property
    def recipient(self) -> Customer:
        return self._recipient

    @property
    def message(self) -> str:
        return self._message

    @property
    def created_on(self) -> date:
        return self._created_on

    def formatted(self) -> str:
        return f"[{self._created_on}] To {self._recipient.name}: {self._message}"

    def is_for(self, customer: Customer) -> bool:
        return self._recipient.customer_id == customer.customer_id
