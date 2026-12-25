"""Branch."""
from typing import List, Optional
from rental import constants as const
from rental.address import Address
from rental.employee import Employee
from rental.inventory import Inventory


class Branch:
    def __init__(self, name: str, address: Address, inventory: Inventory, staff: Optional[List[Employee]] = None) -> None:
        self._name = name
        self._address = address
        self._inventory = inventory
        self._staff = staff if staff is not None else list()

    @property
    def name(self) -> str:
        return self._name

    @property
    def address(self) -> Address:
        return self._address

    @property
    def inventory(self) -> Inventory:
        return self._inventory

    @property
    def staff(self) -> List[Employee]:
        return self._staff.copy()

    def hire(self, employee: Employee) -> int:
        self._staff.append(employee)
        return len(self._staff)

    def dismiss(self, employee_id: int) -> None:
        self._staff = [member for member in self._staff if member.employee_id != employee_id]

    def total_payroll(self) -> float:
        return round(sum(member.monthly_pay() for member in self._staff), const.ROUNDING_DIGITS)

    def staff_names(self) -> List[str]:
        return [member.name for member in self._staff]
