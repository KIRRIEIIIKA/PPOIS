"""Tariff."""
from rental import constants as const
from rental.category import Category


class Tariff:
    def __init__(self, name: str, category: Category, overtime_multiplier: float = const.LATE_FEE_MULTIPLIER) -> None:
        self._name = name
        self._category = category
        self._overtime_multiplier = overtime_multiplier

    @property
    def name(self) -> str:
        return self._name

    @property
    def category(self) -> Category:
        return self._category

    @property
    def overtime_multiplier(self) -> float:
        return self._overtime_multiplier

    def cost_for(self, days: int) -> float:
        weeks, rest_days = divmod(days, const.DAYS_PER_WEEK)
        total = weeks * self._category.weekly_rate() + rest_days * self._category.daily_rate
        return round(total, const.ROUNDING_DIGITS)

    def overtime_rate(self) -> float:
        return round(self._category.daily_rate * self._overtime_multiplier, const.ROUNDING_DIGITS)
