"""Payment."""
from rental.card import Card
from rental.customer import Customer


class Payment:
    def __init__(self, payment_id: int, customer: Customer, card: Card, amount: float, status: str = "pending") -> None:
        self._payment_id = payment_id
        self._customer = customer
        self._card = card
        self._amount = amount
        self._status = status

    @property
    def payment_id(self) -> int:
        return self._payment_id

    @property
    def customer(self) -> Customer:
        return self._customer

    @property
    def card(self) -> Card:
        return self._card

    @property
    def amount(self) -> float:
        return self._amount

    @property
    def status(self) -> str:
        return self._status

    def execute(self) -> None:
        self._card.charge(self._amount)
        self._status = "completed"

    def is_completed(self) -> bool:
        return self._status == "completed"

    def mark_refunded(self) -> None:
        self._status = "refunded"
