"""Manager."""
from rental import constants as const
from rental.employee import Employee


class Manager(Employee):
    def __init__(self, employee_id: int, name: str, position: str, salary: float, approval_limit: float = const.APPROVAL_LIMIT) -> None:
        super().__init__(employee_id=employee_id, name=name, position=position, salary=salary)
        self._approval_limit = approval_limit

    @property
    def approval_limit(self) -> float:
        return self._approval_limit

    def can_approve(self, amount: float) -> bool:
        return amount <= self._approval_limit

    def approve_refund(self, amount: float) -> bool:
        return self.can_approve(amount)
