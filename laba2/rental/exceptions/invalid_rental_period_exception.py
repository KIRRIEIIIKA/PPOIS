"""InvalidRentalPeriodException."""
from rental.exceptions.rental_exception import RentalException


class InvalidRentalPeriodException(RentalException):
    """Rental dates are inconsistent or out of limits."""
