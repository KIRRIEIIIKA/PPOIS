"""Inventory."""
from typing import Dict, List, Optional
from rental.exceptions.item_not_found_exception import ItemNotFoundException
from rental.rental_item import RentalItem
from rental.storage_location import StorageLocation


class Inventory:
    def __init__(self, location: StorageLocation, items: Optional[Dict[int, RentalItem]] = None) -> None:
        self._location = location
        self._items = items if items is not None else dict()

    @property
    def location(self) -> StorageLocation:
        return self._location

    @property
    def items(self) -> Dict[int, RentalItem]:
        return self._items.copy()

    def add_item(self, item: RentalItem) -> None:
        self._location.store(item)
        self._items[item.item_id] = item

    def find(self, item_id: int) -> RentalItem:
        if item_id not in self._items:
            raise ItemNotFoundException(f"Item {item_id} not found")
        return self._items[item_id]

    def remove_item(self, item_id: int) -> RentalItem:
        item = self.find(item_id)
        self._location.retrieve(item)
        return self._items.pop(item_id)

    def available_items(self) -> List[RentalItem]:
        return [item for item in self._items.values() if item.is_rentable()]

    def by_category(self, category_name: str) -> List[RentalItem]:
        return [item for item in self._items.values() if item.category.name == category_name]
