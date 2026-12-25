"""InvalidLicenseException."""
from rental.exceptions.rental_exception import RentalException


class InvalidLicenseException(RentalException):
    """Driver license is missing, expired or of a wrong category."""
