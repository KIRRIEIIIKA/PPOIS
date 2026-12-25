"""Coupon."""
from datetime import date
from rental.discount import Discount
from rental.exceptions.invalid_coupon_exception import InvalidCouponException


class Coupon:
    def __init__(self, code: str, discount: Discount, expiry_date: date, used: bool = False) -> None:
        self._code = code
        self._discount = discount
        self._expiry_date = expiry_date
        self._used = used

    @property
    def code(self) -> str:
        return self._code

    @property
    def discount(self) -> Discount:
        return self._discount

    @property
    def expiry_date(self) -> date:
        return self._expiry_date

    @property
    def used(self) -> bool:
        return self._used

    def is_valid(self, today: date) -> bool:
        return not self._used and today <= self._expiry_date

    def redeem(self, today: date) -> Discount:
        if not self.is_valid(today):
            raise InvalidCouponException(f"Coupon {self._code} is not valid")
        self._used = True
        return self._discount
