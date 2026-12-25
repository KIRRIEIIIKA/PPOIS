"""Tax."""
from rental import constants as const


class Tax:
    def __init__(self, name: str, rate: float = const.TAX_RATE) -> None:
        self._name = name
        self._rate = rate

    @property
    def name(self) -> str:
        return self._name

    @property
    def rate(self) -> float:
        return self._rate

    def tax_for(self, amount: float) -> float:
        return round(amount * self._rate, const.ROUNDING_DIGITS)

    def with_tax(self, amount: float) -> float:
        return round(amount + self.tax_for(amount), const.ROUNDING_DIGITS)
