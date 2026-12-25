"""LoyaltyService."""
from typing import Dict, Optional
from rental.customer import Customer
from rental.discount import Discount
from rental.loyalty_card import LoyaltyCard


class LoyaltyService:
    def __init__(self, cards: Optional[Dict[int, LoyaltyCard]] = None) -> None:
        self._cards = cards if cards is not None else dict()

    @property
    def cards(self) -> Dict[int, LoyaltyCard]:
        return self._cards.copy()

    def enroll(self, customer: Customer) -> LoyaltyCard:
        card = LoyaltyCard(customer.customer_id, customer)
        self._cards[customer.customer_id] = card
        return card

    def award(self, customer: Customer, amount: float) -> int:
        card = self._cards.get(customer.customer_id) or self.enroll(customer)
        return card.add_points(amount)

    def discount_for(self, customer: Customer) -> Discount:
        card = self._cards.get(customer.customer_id)
        percent = card.tier_discount() if card else 0
        return Discount("loyalty", percent)
