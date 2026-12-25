"""DamageReport."""
from rental import constants as const
from rental.customer import Customer
from rental.deposit import Deposit
from rental.rental_item import RentalItem


class DamageReport:
    def __init__(self, report_id: int, item: RentalItem, customer: Customer, description: str, cost: float) -> None:
        self._report_id = report_id
        self._item = item
        self._customer = customer
        self._description = description
        self._cost = cost

    @property
    def report_id(self) -> int:
        return self._report_id

    @property
    def item(self) -> RentalItem:
        return self._item

    @property
    def customer(self) -> Customer:
        return self._customer

    @property
    def description(self) -> str:
        return self._description

    @property
    def cost(self) -> float:
        return self._cost

    def is_major(self) -> bool:
        return self._cost >= const.MAJOR_DAMAGE_COST

    def apply_to_deposit(self, deposit: Deposit) -> float:
        return deposit.forfeit(self._cost)
