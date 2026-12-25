"""CustomerRegistry."""
from datetime import date
from typing import Dict, Optional
from rental.blacklist import Blacklist
from rental.customer import Customer
from rental.exceptions.blacklisted_customer_exception import BlacklistedCustomerException
from rental.exceptions.customer_not_found_exception import CustomerNotFoundException


class CustomerRegistry:
    def __init__(self, blacklist: Blacklist, customers: Optional[Dict[int, Customer]] = None) -> None:
        self._blacklist = blacklist
        self._customers = customers if customers is not None else dict()

    @property
    def blacklist(self) -> Blacklist:
        return self._blacklist

    @property
    def customers(self) -> Dict[int, Customer]:
        return self._customers.copy()

    def register(self, customer: Customer, today: date) -> None:
        customer.validate(today)
        self._customers[customer.customer_id] = customer

    def find(self, customer_id: int) -> Customer:
        if customer_id not in self._customers:
            raise CustomerNotFoundException(f"Customer {customer_id} not found")
        return self._customers[customer_id]

    def remove(self, customer_id: int) -> Customer:
        customer = self.find(customer_id)
        return self._customers.pop(customer.customer_id)

    def ensure_allowed(self, customer: Customer) -> None:
        if self._blacklist.is_listed(customer):
            raise BlacklistedCustomerException(self._blacklist.reason_for(customer))
