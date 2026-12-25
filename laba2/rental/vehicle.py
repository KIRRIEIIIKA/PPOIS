"""Vehicle."""
from rental import constants as const
from rental.rental_item import RentalItem
from rental.category import Category
from rental.item_condition import ItemCondition
from typing import Optional


class Vehicle(RentalItem):
    def __init__(
        self,
        item_id: int,
        name: str,
        category: Category,
        condition: Optional[ItemCondition] = None,
        available: bool = True,
        plate: str = "",
        mileage: int = 0,
        fuel_level: float = const.MAX_FUEL_LEVEL,
        last_service_mileage: int = 0,
    ) -> None:
        super().__init__(item_id=item_id, name=name, category=category, condition=condition, available=available)
        self._plate = plate
        self._mileage = mileage
        self._fuel_level = fuel_level
        self._last_service_mileage = last_service_mileage

    @property
    def plate(self) -> str:
        return self._plate

    @property
    def mileage(self) -> int:
        return self._mileage

    @property
    def fuel_level(self) -> float:
        return self._fuel_level

    @fuel_level.setter
    def fuel_level(self, value: float) -> None:
        self._fuel_level = value

    @property
    def last_service_mileage(self) -> int:
        return self._last_service_mileage

    def drive(self, kilometers: int) -> int:
        self._mileage += kilometers
        return self._mileage

    def refuel(self, amount: float) -> float:
        self._fuel_level = min(const.MAX_FUEL_LEVEL, self._fuel_level + amount)
        return self._fuel_level

    def is_fuel_low(self) -> bool:
        return self._fuel_level < const.LOW_FUEL_LEVEL

    def needs_service(self) -> bool:
        return self._mileage - self._last_service_mileage >= const.SERVICE_INTERVAL_KM

    def record_service(self) -> None:
        self._last_service_mileage = self._mileage
