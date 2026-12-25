"""Category."""
from rental import constants as const


class Category:
    def __init__(self, name: str, daily_rate: float, requires_license: bool = False) -> None:
        self._name = name
        self._daily_rate = daily_rate
        self._requires_license = requires_license

    @property
    def name(self) -> str:
        return self._name

    @property
    def daily_rate(self) -> float:
        return self._daily_rate

    @property
    def requires_license(self) -> bool:
        return self._requires_license

    def weekly_rate(self) -> float:
        week_cost = self._daily_rate * const.DAYS_PER_WEEK
        return round(week_cost * (1 - const.WEEKLY_DISCOUNT_RATE), const.ROUNDING_DIGITS)

    def deposit(self) -> float:
        return round(self._daily_rate * const.DAYS_PER_WEEK * const.DEPOSIT_RATE, const.ROUNDING_DIGITS)
