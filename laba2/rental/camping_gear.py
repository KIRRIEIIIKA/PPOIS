"""CampingGear."""
from rental import constants as const
from rental.rental_item import RentalItem
from rental.category import Category
from rental.item_condition import ItemCondition
from typing import Optional


class CampingGear(RentalItem):
    def __init__(
        self,
        item_id: int,
        name: str,
        category: Category,
        condition: Optional[ItemCondition] = None,
        available: bool = True,
        capacity_persons: int = 1,
        weight_kg: float = 0.0,
    ) -> None:
        super().__init__(item_id=item_id, name=name, category=category, condition=condition, available=available)
        self._capacity_persons = capacity_persons
        self._weight_kg = weight_kg

    @property
    def capacity_persons(self) -> int:
        return self._capacity_persons

    @property
    def weight_kg(self) -> float:
        return self._weight_kg

    def fits_group(self, group_size: int) -> bool:
        return group_size <= self._capacity_persons

    def weight_per_person(self) -> float:
        return round(self._weight_kg / self._capacity_persons, const.ROUNDING_DIGITS)
