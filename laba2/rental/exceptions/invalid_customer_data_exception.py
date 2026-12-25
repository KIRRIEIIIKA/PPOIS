"""InvalidCustomerDataException."""
from rental.exceptions.rental_exception import RentalException


class InvalidCustomerDataException(RentalException):
    """Customer data failed validation."""
