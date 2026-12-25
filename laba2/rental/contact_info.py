"""ContactInfo."""
from rental import constants as const


class ContactInfo:
    def __init__(self, email: str, phone: str) -> None:
        self._email = email
        self._phone = phone

    @property
    def email(self) -> str:
        return self._email

    @property
    def phone(self) -> str:
        return self._phone

    def is_email_valid(self) -> bool:
        local_part, _, domain = self._email.partition("@")
        return bool(local_part) and "." in domain

    def is_phone_valid(self) -> bool:
        digits = [symbol for symbol in self._phone if symbol.isdigit()]
        return len(digits) >= const.MIN_PHONE_DIGITS

    def masked_phone(self) -> str:
        return "*" * (len(self._phone) - const.CARD_MASK_VISIBLE_DIGITS) + self._phone[-const.CARD_MASK_VISIBLE_DIGITS:]
