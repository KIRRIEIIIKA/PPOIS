"""Mechanic."""
from rental.employee import Employee


class Mechanic(Employee):
    def __init__(self, employee_id: int, name: str, position: str, salary: float, serviced_items: int = 0) -> None:
        super().__init__(employee_id=employee_id, name=name, position=position, salary=salary)
        self._serviced_items = serviced_items

    @property
    def serviced_items(self) -> int:
        return self._serviced_items

    def register_service(self) -> int:
        self._serviced_items += 1
        return self._serviced_items
