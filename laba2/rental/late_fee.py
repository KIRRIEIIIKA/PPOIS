"""LateFee."""
from rental import constants as const
from rental.category import Category


class LateFee:
    def __init__(
        self,
        category: Category,
        multiplier: float = const.LATE_FEE_MULTIPLIER,
        grace_days: int = const.LATE_GRACE_DAYS,
    ) -> None:
        self._category = category
        self._multiplier = multiplier
        self._grace_days = grace_days

    @property
    def category(self) -> Category:
        return self._category

    @property
    def multiplier(self) -> float:
        return self._multiplier

    @property
    def grace_days(self) -> int:
        return self._grace_days

    def chargeable_days(self, days_late: int) -> int:
        return max(0, days_late - self._grace_days)

    def calculate(self, days_late: int) -> float:
        daily_fee = self._category.daily_rate * self._multiplier
        return round(daily_fee * self.chargeable_days(days_late), const.ROUNDING_DIGITS)
