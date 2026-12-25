"""CustomerNotFoundException."""
from rental.exceptions.rental_exception import RentalException


class CustomerNotFoundException(RentalException):
    """Customer is not registered."""
