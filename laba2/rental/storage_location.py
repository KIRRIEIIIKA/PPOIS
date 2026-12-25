"""StorageLocation."""
from typing import List, Optional
from rental.exceptions.item_not_available_exception import ItemNotAvailableException
from rental.rental_item import RentalItem


class StorageLocation:
    def __init__(self, name: str, capacity: int, stored: Optional[List[RentalItem]] = None) -> None:
        self._name = name
        self._capacity = capacity
        self._stored = stored if stored is not None else list()

    @property
    def name(self) -> str:
        return self._name

    @property
    def capacity(self) -> int:
        return self._capacity

    @property
    def stored(self) -> List[RentalItem]:
        return self._stored.copy()

    def free_space(self) -> int:
        return self._capacity - len(self._stored)

    def store(self, item: RentalItem) -> None:
        if self.free_space() <= 0:
            raise ItemNotAvailableException(f"Location {self._name} is full")
        self._stored.append(item)

    def retrieve(self, item: RentalItem) -> None:
        self._stored.remove(item)
