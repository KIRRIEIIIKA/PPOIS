"""Shift."""
from datetime import date
from rental import constants as const
from rental.employee import Employee


class Shift:
    def __init__(self, employee: Employee, work_date: date, hours: float) -> None:
        self._employee = employee
        self._work_date = work_date
        self._hours = hours

    @property
    def employee(self) -> Employee:
        return self._employee

    @property
    def work_date(self) -> date:
        return self._work_date

    @property
    def hours(self) -> float:
        return self._hours

    def overtime_hours(self) -> float:
        return max(0.0, self._hours - const.STANDARD_SHIFT_HOURS)

    def pay(self, hourly_rate: float) -> float:
        extra = self.overtime_hours() * hourly_rate * const.OVERTIME_PAY_MULTIPLIER
        return round(min(self._hours, const.STANDARD_SHIFT_HOURS) * hourly_rate + extra, const.ROUNDING_DIGITS)
