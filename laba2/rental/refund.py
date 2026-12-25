"""Refund."""
from rental.exceptions.contract_exception import ContractException
from rental.manager import Manager
from rental.payment import Payment


class Refund:
    def __init__(self, refund_id: int, payment: Payment, amount: float, approver: Manager) -> None:
        self._refund_id = refund_id
        self._payment = payment
        self._amount = amount
        self._approver = approver

    @property
    def refund_id(self) -> int:
        return self._refund_id

    @property
    def payment(self) -> Payment:
        return self._payment

    @property
    def amount(self) -> float:
        return self._amount

    @property
    def approver(self) -> Manager:
        return self._approver

    def is_approved(self) -> bool:
        return self._approver.approve_refund(self._amount) and self._amount <= self._payment.amount

    def process(self) -> float:
        if not self.is_approved():
            raise ContractException("Refund was not approved")
        self._payment.card.top_up(self._amount)
        self._payment.mark_refunded()
        return self._amount
