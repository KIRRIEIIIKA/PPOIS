"""DamageAssessor."""
from typing import List, Optional
from rental.customer import Customer
from rental.damage_report import DamageReport
from rental.deposit import Deposit
from rental.insurance import Insurance
from rental.manager import Manager
from rental.rental_item import RentalItem


class DamageAssessor:
    def __init__(self, manager: Manager, reports: Optional[List[DamageReport]] = None) -> None:
        self._manager = manager
        self._reports = reports if reports is not None else list()

    @property
    def manager(self) -> Manager:
        return self._manager

    @property
    def reports(self) -> List[DamageReport]:
        return self._reports.copy()

    def assess(self, item: RentalItem, customer: Customer, description: str, cost: float) -> DamageReport:
        report = DamageReport(len(self._reports) + 1, item, customer, description, cost)
        self._reports.append(report)
        return report

    def settle(self, report: DamageReport, deposit: Deposit, insurance: Optional[Insurance]) -> float:
        if insurance and insurance.covers(report.cost):
            return 0.0
        return report.apply_to_deposit(deposit)

    def major_reports(self) -> List[DamageReport]:
        return [report for report in self._reports if report.is_major()]
