"""Review."""
from rental import constants as const
from rental.customer import Customer
from rental.rental_item import RentalItem


class Review:
    def __init__(self, customer: Customer, item: RentalItem, rating: int, comment: str = "") -> None:
        self._customer = customer
        self._item = item
        self._rating = rating
        self._comment = comment

    @property
    def customer(self) -> Customer:
        return self._customer

    @property
    def item(self) -> RentalItem:
        return self._item

    @property
    def rating(self) -> int:
        return self._rating

    @property
    def comment(self) -> str:
        return self._comment

    def is_valid(self) -> bool:
        return const.MIN_RATING <= self._rating <= const.MAX_RATING

    def is_positive(self) -> bool:
        return self._rating >= const.POSITIVE_RATING
