"""Blacklist."""
from typing import Dict, Optional
from rental.customer import Customer


class Blacklist:
    def __init__(self, reasons: Optional[Dict[int, str]] = None) -> None:
        self._reasons = reasons if reasons is not None else dict()

    @property
    def reasons(self) -> Dict[int, str]:
        return self._reasons.copy()

    def add(self, customer: Customer, reason: str) -> None:
        customer.blacklisted = True
        self._reasons[customer.customer_id] = reason

    def remove(self, customer: Customer) -> None:
        customer.blacklisted = False
        self._reasons.pop(customer.customer_id, None)

    def is_listed(self, customer: Customer) -> bool:
        return customer.customer_id in self._reasons

    def reason_for(self, customer: Customer) -> str:
        return self._reasons.get(customer.customer_id, "")
