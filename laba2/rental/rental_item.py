"""RentalItem."""
from rental.category import Category
from rental.exceptions.item_not_available_exception import ItemNotAvailableException
from rental.item_condition import ItemCondition
from typing import Optional


class RentalItem:
    def __init__(
        self,
        item_id: int,
        name: str,
        category: Category,
        condition: Optional[ItemCondition] = None,
        available: bool = True,
    ) -> None:
        self._item_id = item_id
        self._name = name
        self._category = category
        self._condition = condition if condition is not None else ItemCondition()
        self._available = available

    @property
    def item_id(self) -> int:
        return self._item_id

    @property
    def name(self) -> str:
        return self._name

    @property
    def category(self) -> Category:
        return self._category

    @property
    def condition(self) -> ItemCondition:
        return self._condition

    @property
    def available(self) -> bool:
        return self._available

    def is_rentable(self) -> bool:
        return self._available and self._condition.is_acceptable()

    def mark_rented(self) -> None:
        if not self.is_rentable():
            raise ItemNotAvailableException(f"Item {self._name} is not available")
        self._available = False

    def mark_returned(self) -> None:
        self._available = True
        self._condition.degrade()

    def daily_rate(self) -> float:
        return self._category.daily_rate
