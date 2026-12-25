"""ItemNotFoundException."""
from rental.exceptions.rental_exception import RentalException


class ItemNotFoundException(RentalException):
    """Rental item does not exist in the inventory."""
