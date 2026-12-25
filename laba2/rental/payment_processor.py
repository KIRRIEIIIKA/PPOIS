"""PaymentProcessor."""
from datetime import date
from typing import List, Optional
from rental import constants as const
from rental.card import Card
from rental.cashier import Cashier
from rental.customer import Customer
from rental.manager import Manager
from rental.payment import Payment
from rental.receipt import Receipt
from rental.refund import Refund


class PaymentProcessor:
    def __init__(self, cashier: Cashier, payments: Optional[List[Payment]] = None) -> None:
        self._cashier = cashier
        self._payments = payments if payments is not None else list()

    @property
    def cashier(self) -> Cashier:
        return self._cashier

    @property
    def payments(self) -> List[Payment]:
        return self._payments.copy()

    def pay(self, customer: Customer, card: Card, amount: float) -> Payment:
        payment = Payment(len(self._payments) + 1, customer, card, amount)
        payment.execute()
        self._cashier.register_payment()
        self._payments.append(payment)
        return payment

    def issue_receipt(self, payment: Payment, today: date) -> Receipt:
        return Receipt(payment, today)

    def refund(self, payment: Payment, amount: float, manager: Manager) -> float:
        return Refund(len(self._payments) + 1, payment, amount, manager).process()

    def total_collected(self) -> float:
        return round(sum(pay.amount for pay in self._payments if pay.is_completed()), const.ROUNDING_DIGITS)
