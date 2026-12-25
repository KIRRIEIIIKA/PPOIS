"""Custom exceptions of the rental domain."""
from rental.exceptions.blacklisted_customer_exception import BlacklistedCustomerException
from rental.exceptions.contract_exception import ContractException
from rental.exceptions.customer_not_found_exception import CustomerNotFoundException
from rental.exceptions.insufficient_funds_exception import InsufficientFundsException
from rental.exceptions.invalid_coupon_exception import InvalidCouponException
from rental.exceptions.invalid_customer_data_exception import InvalidCustomerDataException
from rental.exceptions.invalid_license_exception import InvalidLicenseException
from rental.exceptions.invalid_rental_period_exception import InvalidRentalPeriodException
from rental.exceptions.item_not_available_exception import ItemNotAvailableException
from rental.exceptions.item_not_found_exception import ItemNotFoundException
from rental.exceptions.rental_exception import RentalException
from rental.exceptions.rental_limit_exceeded_exception import RentalLimitExceededException
from rental.exceptions.reservation_exception import ReservationException

__all__ = [
    "BlacklistedCustomerException",
    "ContractException",
    "CustomerNotFoundException",
    "InsufficientFundsException",
    "InvalidCouponException",
    "InvalidCustomerDataException",
    "InvalidLicenseException",
    "InvalidRentalPeriodException",
    "ItemNotAvailableException",
    "ItemNotFoundException",
    "RentalException",
    "RentalLimitExceededException",
    "ReservationException",
]
