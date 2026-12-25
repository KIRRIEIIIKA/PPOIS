"""RentalLimitExceededException."""
from rental.exceptions.rental_exception import RentalException


class RentalLimitExceededException(RentalException):
    """Customer exceeded the allowed number of active rentals."""
