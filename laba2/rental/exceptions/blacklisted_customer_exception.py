"""BlacklistedCustomerException."""
from rental.exceptions.rental_exception import RentalException


class BlacklistedCustomerException(RentalException):
    """Customer is on the blacklist."""
