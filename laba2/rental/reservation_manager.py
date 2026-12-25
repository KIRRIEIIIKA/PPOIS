"""ReservationManager."""
from datetime import date
from typing import List, Optional
from rental.customer import Customer
from rental.exceptions.reservation_exception import ReservationException
from rental.inventory import Inventory
from rental.reservation import Reservation


class ReservationManager:
    def __init__(self, inventory: Inventory, reservations: Optional[List[Reservation]] = None) -> None:
        self._inventory = inventory
        self._reservations = reservations if reservations is not None else list()

    @property
    def inventory(self) -> Inventory:
        return self._inventory

    @property
    def reservations(self) -> List[Reservation]:
        return self._reservations.copy()

    def reserve(self, customer: Customer, item_id: int, start: date, end: date) -> Reservation:
        item = self._inventory.find(item_id)
        reservation = Reservation(len(self._reservations) + 1, customer, item, start, end)
        reservation.confirm()
        if any(reservation.overlaps(existing) for existing in self.active_reservations()):
            raise ReservationException(f"Item {item.name} is already reserved for these dates")
        self._reservations.append(reservation)
        return reservation

    def active_reservations(self) -> List[Reservation]:
        return [booking for booking in self._reservations if booking.status == "confirmed"]

    def cancel(self, reservation_id: int) -> None:
        for booking in self._reservations:
            if booking.reservation_id == reservation_id:
                booking.cancel()
                return
        raise ReservationException(f"Reservation {reservation_id} not found")

    def reservations_of(self, customer: Customer) -> List[Reservation]:
        return [booking for booking in self.active_reservations() if booking.customer is customer]
