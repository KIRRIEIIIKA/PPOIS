"""ItemCondition."""
from rental import constants as const


class ItemCondition:
    def __init__(self, score: int = const.MAX_CONDITION, notes: str = "") -> None:
        self._score = score
        self._notes = notes

    @property
    def score(self) -> int:
        return self._score

    @property
    def notes(self) -> str:
        return self._notes

    def degrade(self, amount: int = const.WEAR_PER_RENTAL) -> int:
        self._score = max(const.MIN_CONDITION, self._score - amount)
        return self._score

    def repair(self) -> int:
        self._score = const.MAX_CONDITION
        return self._score

    def is_acceptable(self) -> bool:
        return self._score >= const.ACCEPTABLE_CONDITION
