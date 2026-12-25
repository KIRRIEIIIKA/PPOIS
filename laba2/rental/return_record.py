"""ReturnRecord."""
from datetime import date
from rental.rental_contract import RentalContract


class ReturnRecord:
    def __init__(self, contract: RentalContract, returned_on: date, condition_score: int) -> None:
        self._contract = contract
        self._returned_on = returned_on
        self._condition_score = condition_score

    @property
    def contract(self) -> RentalContract:
        return self._contract

    @property
    def returned_on(self) -> date:
        return self._returned_on

    @property
    def condition_score(self) -> int:
        return self._condition_score

    def days_late(self) -> int:
        return max(0, (self._returned_on - self._contract.due_date).days)

    def is_late(self) -> bool:
        return self.days_late() > 0

    def is_damaged(self) -> bool:
        return self._condition_score < self._contract.item.condition.score
