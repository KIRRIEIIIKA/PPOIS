"""Receipt."""
from datetime import date
from rental.payment import Payment


class Receipt:
    def __init__(self, payment: Payment, issued_on: date) -> None:
        self._payment = payment
        self._issued_on = issued_on

    @property
    def payment(self) -> Payment:
        return self._payment

    @property
    def issued_on(self) -> date:
        return self._issued_on

    def text(self) -> str:
        return f"Receipt #{self._payment.payment_id} {self._issued_on}: {self._payment.amount:.2f}"

    def is_paid(self) -> bool:
        return self._payment.is_completed()
