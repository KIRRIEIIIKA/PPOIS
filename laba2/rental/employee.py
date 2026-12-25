"""Employee."""
from rental import constants as const


class Employee:
    def __init__(self, employee_id: int, name: str, position: str, salary: float) -> None:
        self._employee_id = employee_id
        self._name = name
        self._position = position
        self._salary = salary

    @property
    def employee_id(self) -> int:
        return self._employee_id

    @property
    def name(self) -> str:
        return self._name

    @property
    def position(self) -> str:
        return self._position

    @property
    def salary(self) -> float:
        return self._salary

    def raise_salary(self, percent: float) -> float:
        if percent > const.RAISE_LIMIT_PERCENT:
            raise ValueError("Raise exceeds the allowed limit")
        self._salary = round(self._salary * (1 + percent / const.PERCENT_BASE), const.ROUNDING_DIGITS)
        return self._salary

    def monthly_pay(self, bonus: float = 0.0) -> float:
        return self._salary + bonus
