"""Waitlist."""
from typing import List, Optional
from rental.customer import Customer
from rental.rental_item import RentalItem


class Waitlist:
    def __init__(self, item: RentalItem, queue: Optional[List[Customer]] = None) -> None:
        self._item = item
        self._queue = queue if queue is not None else list()

    @property
    def item(self) -> RentalItem:
        return self._item

    @property
    def queue(self) -> List[Customer]:
        return self._queue.copy()

    def join(self, customer: Customer) -> int:
        if customer not in self._queue:
            self._queue.append(customer)
        return self.position(customer)

    def position(self, customer: Customer) -> int:
        return self._queue.index(customer) + 1

    def next_customer(self) -> Optional[Customer]:
        return self._queue.pop(0) if self._queue else None
