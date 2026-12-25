"""Customer."""
from datetime import date
from typing import Optional
from rental import constants as const
from rental.address import Address
from rental.contact_info import ContactInfo
from rental.driver_license import DriverLicense
from rental.exceptions.invalid_customer_data_exception import InvalidCustomerDataException


class Customer:
    def __init__(
        self,
        customer_id: int,
        name: str,
        birth_date: date,
        contact: ContactInfo,
        address: Address,
        license: Optional[DriverLicense] = None,
        blacklisted: bool = False,
    ) -> None:
        self._customer_id = customer_id
        self._name = name
        self._birth_date = birth_date
        self._contact = contact
        self._address = address
        self._license = license
        self._blacklisted = blacklisted

    @property
    def customer_id(self) -> int:
        return self._customer_id

    @property
    def name(self) -> str:
        return self._name

    @property
    def birth_date(self) -> date:
        return self._birth_date

    @property
    def contact(self) -> ContactInfo:
        return self._contact

    @property
    def address(self) -> Address:
        return self._address

    @property
    def license(self) -> Optional[DriverLicense]:
        return self._license

    @license.setter
    def license(self, value: Optional[DriverLicense]) -> None:
        self._license = value

    @property
    def blacklisted(self) -> bool:
        return self._blacklisted

    @blacklisted.setter
    def blacklisted(self, value: bool) -> None:
        self._blacklisted = value

    def age(self, today: date) -> int:
        had_birthday = (today.month, today.day) >= (self._birth_date.month, self._birth_date.day)
        return today.year - self._birth_date.year - (0 if had_birthday else 1)

    def is_adult(self, today: date) -> bool:
        return self.age(today) >= const.MIN_CUSTOMER_AGE

    def has_valid_license(self, today: date, category: str) -> bool:
        return self._license is not None and not self._license.is_expired(today) and self._license.allows(category)

    def validate(self, today: date) -> None:
        if not self._name or not self._contact.is_email_valid() or not self.is_adult(today):
            raise InvalidCustomerDataException(f"Invalid data for customer {self._customer_id}")

    def update_contact(self, contact: ContactInfo) -> None:
        self._contact = contact

    def relocate(self, address: Address) -> None:
        self._address = address
