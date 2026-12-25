"""ReservationException."""
from rental.exceptions.rental_exception import RentalException


class ReservationException(RentalException):
    """Reservation cannot be created or changed."""
