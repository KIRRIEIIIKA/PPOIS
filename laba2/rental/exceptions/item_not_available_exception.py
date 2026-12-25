"""ItemNotAvailableException."""
from rental.exceptions.rental_exception import RentalException


class ItemNotAvailableException(RentalException):
    """Rental item is already rented, reserved or broken."""
