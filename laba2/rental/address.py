"""Address."""
from rental import constants as const


class Address:
    def __init__(self, street: str, city: str, postal_code: str) -> None:
        self._street = street
        self._city = city
        self._postal_code = postal_code

    @property
    def street(self) -> str:
        return self._street

    @property
    def city(self) -> str:
        return self._city

    @property
    def postal_code(self) -> str:
        return self._postal_code

    def is_valid(self) -> bool:
        return bool(self._street and self._city) and len(self._postal_code) >= const.MIN_POSTAL_CODE_LENGTH

    def full_address(self) -> str:
        return f"{self._street}, {self._city} {self._postal_code}"

    def same_city(self, other: "Address") -> bool:
        return self._city.lower() == other.city.lower()
