"""Deposit."""
from rental import constants as const
from rental.customer import Customer


class Deposit:
    def __init__(self, customer: Customer, amount: float, held: bool = False, forfeited: float = 0.0) -> None:
        self._customer = customer
        self._amount = amount
        self._held = held
        self._forfeited = forfeited

    @property
    def customer(self) -> Customer:
        return self._customer

    @property
    def amount(self) -> float:
        return self._amount

    @property
    def held(self) -> bool:
        return self._held

    @property
    def forfeited(self) -> float:
        return self._forfeited

    def hold(self) -> None:
        self._held = True

    def forfeit(self, damage_cost: float) -> float:
        self._forfeited = min(self._amount, damage_cost)
        return self._forfeited

    def release(self) -> float:
        self._held = False
        return round(self._amount - self._forfeited, const.ROUNDING_DIGITS)
