"""Reservation."""
from datetime import date
from rental import constants as const
from rental.customer import Customer
from rental.exceptions.reservation_exception import ReservationException
from rental.rental_item import RentalItem


class Reservation:
    def __init__(
        self,
        reservation_id: int,
        customer: Customer,
        item: RentalItem,
        start_date: date,
        end_date: date,
        status: str = "pending",
    ) -> None:
        self._reservation_id = reservation_id
        self._customer = customer
        self._item = item
        self._start_date = start_date
        self._end_date = end_date
        self._status = status

    @property
    def reservation_id(self) -> int:
        return self._reservation_id

    @property
    def customer(self) -> Customer:
        return self._customer

    @property
    def item(self) -> RentalItem:
        return self._item

    @property
    def start_date(self) -> date:
        return self._start_date

    @property
    def end_date(self) -> date:
        return self._end_date

    @property
    def status(self) -> str:
        return self._status

    def duration_days(self) -> int:
        return (self._end_date - self._start_date).days

    def confirm(self) -> None:
        if self.duration_days() < const.MIN_RENTAL_DAYS:
            raise ReservationException("Reservation must last at least one day")
        self._status = "confirmed"

    def cancel(self) -> None:
        self._status = "cancelled"

    def overlaps(self, other: "Reservation") -> bool:
        same_item = self._item.item_id == other.item.item_id
        return same_item and self._start_date < other.end_date and other.start_date < self._end_date
