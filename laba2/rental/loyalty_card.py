"""LoyaltyCard."""
from rental import constants as const
from rental.customer import Customer
from rental.exceptions.insufficient_funds_exception import InsufficientFundsException


class LoyaltyCard:
    def __init__(self, card_id: int, owner: Customer, points: int = 0, tier: str = "bronze") -> None:
        self._card_id = card_id
        self._owner = owner
        self._points = points
        self._tier = tier

    @property
    def card_id(self) -> int:
        return self._card_id

    @property
    def owner(self) -> Customer:
        return self._owner

    @property
    def points(self) -> int:
        return self._points

    @property
    def tier(self) -> str:
        return self._tier

    def add_points(self, amount: float) -> int:
        self._points += int(amount * const.POINTS_PER_CURRENCY_UNIT)
        self._tier = self.compute_tier()
        return self._points

    def compute_tier(self) -> str:
        if self._points >= const.GOLD_THRESHOLD:
            return "gold"
        return "silver" if self._points >= const.SILVER_THRESHOLD else "bronze"

    def redeem_points(self, points: int) -> int:
        if points > self._points:
            raise InsufficientFundsException("Not enough loyalty points")
        self._points -= points
        self._tier = self.compute_tier()
        return self._points

    def tier_discount(self) -> int:
        return {"gold": const.GOLD_DISCOUNT, "silver": const.SILVER_DISCOUNT}.get(self._tier, 0)
