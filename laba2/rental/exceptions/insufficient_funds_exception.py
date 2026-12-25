"""InsufficientFundsException."""
from rental.exceptions.rental_exception import RentalException


class InsufficientFundsException(RentalException):
    """Payment method has not enough money."""
