"""MaintenanceScheduler."""
from datetime import date
from typing import List, Optional
from rental import constants as const
from rental.maintenance_record import MaintenanceRecord
from rental.mechanic import Mechanic
from rental.rental_item import RentalItem


class MaintenanceScheduler:
    def __init__(self, mechanic: Mechanic, records: Optional[List[MaintenanceRecord]] = None) -> None:
        self._mechanic = mechanic
        self._records = records if records is not None else list()

    @property
    def mechanic(self) -> Mechanic:
        return self._mechanic

    @property
    def records(self) -> List[MaintenanceRecord]:
        return self._records.copy()

    def service(self, item: RentalItem, today: date, cost: float) -> MaintenanceRecord:
        record = MaintenanceRecord(len(self._records) + 1, item, self._mechanic, today, cost)
        item.condition.repair()
        self._mechanic.register_service()
        self._records.append(record)
        return record

    def due_records(self, today: date) -> List[MaintenanceRecord]:
        return [record for record in self._records if record.is_due(today)]

    def total_cost(self) -> float:
        return round(sum(record.cost for record in self._records), const.ROUNDING_DIGITS)
