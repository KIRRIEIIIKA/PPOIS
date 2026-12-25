"""ContractException."""
from rental.exceptions.rental_exception import RentalException


class ContractException(RentalException):
    """Rental contract is in a state that forbids the operation."""
