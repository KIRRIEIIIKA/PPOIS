"""Invoice."""
from typing import List, Optional
from rental import constants as const
from rental.customer import Customer
from rental.invoice_line import InvoiceLine
from rental.tax import Tax


class Invoice:
    def __init__(self, invoice_id: int, customer: Customer, tax: Tax, lines: Optional[List[InvoiceLine]] = None) -> None:
        self._invoice_id = invoice_id
        self._customer = customer
        self._tax = tax
        self._lines = lines if lines is not None else list()

    @property
    def invoice_id(self) -> int:
        return self._invoice_id

    @property
    def customer(self) -> Customer:
        return self._customer

    @property
    def tax(self) -> Tax:
        return self._tax

    @property
    def lines(self) -> List[InvoiceLine]:
        return self._lines.copy()

    def add_line(self, line: InvoiceLine) -> None:
        self._lines.append(line)

    def subtotal(self) -> float:
        return round(sum(line.total() for line in self._lines), const.ROUNDING_DIGITS)

    def total(self) -> float:
        return self._tax.with_tax(self.subtotal())

    def describe(self) -> List[str]:
        return [f"{line.description}: {line.total():.2f}" for line in self._lines]
