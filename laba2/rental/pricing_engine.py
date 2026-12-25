"""PricingEngine."""
from typing import Optional
from rental.discount import Discount
from rental.insurance import Insurance
from rental.tariff import Tariff
from rental.tax import Tax


class PricingEngine:
    def __init__(self, tariff: Tariff, tax: Tax, insurance: Optional[Insurance] = None) -> None:
        self._tariff = tariff
        self._tax = tax
        self._insurance = insurance

    @property
    def tariff(self) -> Tariff:
        return self._tariff

    @property
    def tax(self) -> Tax:
        return self._tax

    @property
    def insurance(self) -> Optional[Insurance]:
        return self._insurance

    @insurance.setter
    def insurance(self, value: Optional[Insurance]) -> None:
        self._insurance = value

    def base_price(self, days: int) -> float:
        return self._tariff.cost_for(days)

    def quote(self, days: int, discount: Optional[Discount] = None) -> float:
        price = self.base_price(days)
        if self._insurance:
            price += self._insurance.premium(days)
        if discount:
            price = discount.apply(price, days)
        return self._tax.with_tax(price)
