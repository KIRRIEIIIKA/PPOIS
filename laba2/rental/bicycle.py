"""Bicycle."""
from rental import constants as const
from rental.rental_item import RentalItem
from rental.category import Category
from rental.item_condition import ItemCondition
from typing import Optional


class Bicycle(RentalItem):
    def __init__(
        self,
        item_id: int,
        name: str,
        category: Category,
        condition: Optional[ItemCondition] = None,
        available: bool = True,
        frame_size: int = 0,
        gears: int = 1,
    ) -> None:
        super().__init__(item_id=item_id, name=name, category=category, condition=condition, available=available)
        self._frame_size = frame_size
        self._gears = gears

    @property
    def frame_size(self) -> int:
        return self._frame_size

    @property
    def gears(self) -> int:
        return self._gears

    def suits_height(self, height_cm: int) -> bool:
        return abs(height_cm - self._frame_size) <= const.HEIGHT_TOLERANCE_CM

    def is_multi_speed(self) -> bool:
        return self._gears > 1
