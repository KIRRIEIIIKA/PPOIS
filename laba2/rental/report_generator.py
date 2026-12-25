"""ReportGenerator."""
from datetime import date
from rental import constants as const
from rental.rental_service import RentalService
from rental.report import Report


class ReportGenerator:
    def __init__(self, service: RentalService) -> None:
        self._service = service

    @property
    def service(self) -> RentalService:
        return self._service

    def revenue_report(self, today: date) -> Report:
        report = Report("Revenue", today)
        for contract in self._service.contracts:
            report.add_line(f"Contract {contract.contract_id}: {contract.total_price():.2f}")
        return report

    def overdue_report(self, today: date) -> Report:
        report = Report("Overdue", today)
        for contract in self._service.contracts:
            if contract.is_overdue(today):
                report.add_line(f"Contract {contract.contract_id}: {contract.days_late(today)} days late")
        return report

    def total_revenue(self) -> float:
        return round(sum(contract.total_price() for contract in self._service.contracts), const.ROUNDING_DIGITS)
