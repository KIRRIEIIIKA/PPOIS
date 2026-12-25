"""MaintenanceRecord."""
from datetime import date, timedelta
from rental import constants as const
from rental.mechanic import Mechanic
from rental.rental_item import RentalItem


class MaintenanceRecord:
    def __init__(self, record_id: int, item: RentalItem, mechanic: Mechanic, performed_on: date, cost: float) -> None:
        self._record_id = record_id
        self._item = item
        self._mechanic = mechanic
        self._performed_on = performed_on
        self._cost = cost

    @property
    def record_id(self) -> int:
        return self._record_id

    @property
    def item(self) -> RentalItem:
        return self._item

    @property
    def mechanic(self) -> Mechanic:
        return self._mechanic

    @property
    def performed_on(self) -> date:
        return self._performed_on

    @property
    def cost(self) -> float:
        return self._cost

    def next_service_date(self) -> date:
        return self._performed_on + timedelta(days=const.SERVICE_INTERVAL_DAYS)

    def is_due(self, today: date) -> bool:
        return today >= self.next_service_date()
