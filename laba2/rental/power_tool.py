"""PowerTool."""
from rental import constants as const
from rental.rental_item import RentalItem
from rental.category import Category
from rental.item_condition import ItemCondition
from typing import Optional


class PowerTool(RentalItem):
    def __init__(
        self,
        item_id: int,
        name: str,
        category: Category,
        condition: Optional[ItemCondition] = None,
        available: bool = True,
        power_watts: int = 0,
        needs_training: bool = False,
    ) -> None:
        super().__init__(item_id=item_id, name=name, category=category, condition=condition, available=available)
        self._power_watts = power_watts
        self._needs_training = needs_training

    @property
    def power_watts(self) -> int:
        return self._power_watts

    @property
    def needs_training(self) -> bool:
        return self._needs_training

    def requires_instruction(self) -> bool:
        return self._needs_training

    def power_class(self) -> str:
        return "heavy" if self._power_watts > const.HEAVY_TOOL_WATTS else "light"
