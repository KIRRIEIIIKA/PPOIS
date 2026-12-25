"""InvalidCouponException."""
from rental.exceptions.rental_exception import RentalException


class InvalidCouponException(RentalException):
    """Coupon is expired, used or unknown."""
