"""RentalContract."""
from datetime import date
from typing import Optional
from rental.customer import Customer
from rental.deposit import Deposit
from rental.discount import Discount
from rental.exceptions.contract_exception import ContractException
from rental.pricing_engine import PricingEngine
from rental.rental_item import RentalItem


class RentalContract:
    def __init__(
        self,
        contract_id: int,
        customer: Customer,
        item: RentalItem,
        start_date: date,
        due_date: date,
        pricing: PricingEngine,
        deposit: Deposit,
        returned_on: Optional[date] = None,
    ) -> None:
        self._contract_id = contract_id
        self._customer = customer
        self._item = item
        self._start_date = start_date
        self._due_date = due_date
        self._pricing = pricing
        self._deposit = deposit
        self._returned_on = returned_on

    @property
    def contract_id(self) -> int:
        return self._contract_id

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
    def due_date(self) -> date:
        return self._due_date

    @property
    def pricing(self) -> PricingEngine:
        return self._pricing

    @property
    def deposit(self) -> Deposit:
        return self._deposit

    @property
    def returned_on(self) -> Optional[date]:
        return self._returned_on

    def rental_days(self) -> int:
        return (self._due_date - self._start_date).days

    def total_price(self, discount: Optional[Discount] = None) -> float:
        return self._pricing.quote(self.rental_days(), discount)

    def is_active(self) -> bool:
        return self._returned_on is None

    def days_late(self, today: date) -> int:
        end = self._returned_on or today
        return max(0, (end - self._due_date).days)

    def is_overdue(self, today: date) -> bool:
        return self.is_active() and today > self._due_date

    def close(self, returned_on: date) -> None:
        if not self.is_active():
            raise ContractException(f"Contract {self._contract_id} is already closed")
        self._returned_on = returned_on
