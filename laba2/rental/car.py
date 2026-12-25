"""Car."""
from rental.vehicle import Vehicle
from rental.category import Category
from rental.item_condition import ItemCondition
from rental import constants as const
from typing import Optional


class Car(Vehicle):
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
        seats: int = 5,
        automatic: bool = True,
    ) -> None:
        super().__init__(
            item_id=item_id,
            name=name,
            category=category,
            condition=condition,
            available=available,
            plate=plate,
            mileage=mileage,
            fuel_level=fuel_level,
            last_service_mileage=last_service_mileage,
        )
        self._seats = seats
        self._automatic = automatic

    @property
    def seats(self) -> int:
        return self._seats

    @property
    def automatic(self) -> bool:
        return self._automatic

    @automatic.setter
    def automatic(self, value: bool) -> None:
        self._automatic = value

    def fits_passengers(self, passengers: int) -> bool:
        return passengers <= self._seats

    def transmission(self) -> str:
        return "automatic" if self._automatic else "manual"
