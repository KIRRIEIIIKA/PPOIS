"""Cashier."""
from rental.employee import Employee


class Cashier(Employee):
    def __init__(self, employee_id: int, name: str, position: str, salary: float, processed_payments: int = 0) -> None:
        super().__init__(employee_id=employee_id, name=name, position=position, salary=salary)
        self._processed_payments = processed_payments

    @property
    def processed_payments(self) -> int:
        return self._processed_payments

    def register_payment(self) -> int:
        self._processed_payments += 1
        return self._processed_payments
