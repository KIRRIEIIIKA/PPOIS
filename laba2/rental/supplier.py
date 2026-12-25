"""Supplier."""
from typing import List, Optional
from rental.accessory import Accessory
from rental.contact_info import ContactInfo


class Supplier:
    def __init__(self, name: str, contact: ContactInfo, delivered: Optional[List[Accessory]] = None) -> None:
        self._name = name
        self._contact = contact
        self._delivered = delivered if delivered is not None else list()

    @property
    def name(self) -> str:
        return self._name

    @property
    def contact(self) -> ContactInfo:
        return self._contact

    @property
    def delivered(self) -> List[Accessory]:
        return self._delivered.copy()

    def deliver(self, accessory: Accessory, quantity: int) -> int:
        self._delivered.append(accessory)
        return accessory.restock(quantity)

    def delivered_names(self) -> List[str]:
        return [accessory.name for accessory in self._delivered]
