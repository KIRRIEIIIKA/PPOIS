"""Insurance."""
from rental import constants as const


class Insurance:
    def __init__(self, plan_name: str, daily_cost: float, coverage_limit: float) -> None:
        self._plan_name = plan_name
        self._daily_cost = daily_cost
        self._coverage_limit = coverage_limit

    @property
    def plan_name(self) -> str:
        return self._plan_name

    @property
    def daily_cost(self) -> float:
        return self._daily_cost

    @property
    def coverage_limit(self) -> float:
        return self._coverage_limit

    def premium(self, days: int) -> float:
        return round(self._daily_cost * days, const.ROUNDING_DIGITS)

    def covers(self, damage_cost: float) -> bool:
        return damage_cost <= self._coverage_limit

    def payout(self, damage_cost: float) -> float:
        return min(damage_cost, self._coverage_limit)
