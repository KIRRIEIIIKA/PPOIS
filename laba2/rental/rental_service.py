"""RentalService."""
from datetime import date, timedelta
from typing import List, Optional
from rental import constants as const
from rental.audit_log import AuditLog
from rental.customer import Customer
from rental.customer_registry import CustomerRegistry
from rental.deposit import Deposit
from rental.exceptions.contract_exception import ContractException
from rental.exceptions.invalid_license_exception import InvalidLicenseException
from rental.exceptions.invalid_rental_period_exception import InvalidRentalPeriodException
from rental.exceptions.rental_limit_exceeded_exception import RentalLimitExceededException
from rental.inventory import Inventory
from rental.pricing_engine import PricingEngine
from rental.rental_contract import RentalContract
from rental.rental_item import RentalItem
from rental.return_record import ReturnRecord


class RentalService:
    def __init__(
        self,
        registry: CustomerRegistry,
        inventory: Inventory,
        audit: AuditLog,
        contracts: Optional[List[RentalContract]] = None,
    ) -> None:
        self._registry = registry
        self._inventory = inventory
        self._audit = audit
        self._contracts = contracts if contracts is not None else list()

    @property
    def registry(self) -> CustomerRegistry:
        return self._registry

    @property
    def inventory(self) -> Inventory:
        return self._inventory

    @property
    def audit(self) -> AuditLog:
        return self._audit

    @property
    def contracts(self) -> List[RentalContract]:
        return self._contracts.copy()

    def active_contracts(self, customer: Customer) -> List[RentalContract]:
        return [contract for contract in self._contracts if contract.customer is customer and contract.is_active()]

    def find_contract(self, contract_id: int) -> RentalContract:
        for contract in self._contracts:
            if contract.contract_id == contract_id:
                return contract
        raise ContractException(f"Contract {contract_id} not found")

    def check_eligibility(self, customer: Customer, item: RentalItem, start: date, days: int) -> None:
        self._registry.ensure_allowed(customer)
        if not const.MIN_RENTAL_DAYS <= days <= const.MAX_RENTAL_DAYS:
            raise InvalidRentalPeriodException(f"Rental period must be {const.MIN_RENTAL_DAYS}-{const.MAX_RENTAL_DAYS} days")
        if len(self.active_contracts(customer)) >= const.MAX_ACTIVE_RENTALS:
            raise RentalLimitExceededException(f"{customer.name} has too many active rentals")
        if item.category.requires_license and not customer.has_valid_license(start, "B"):
            raise InvalidLicenseException(f"{customer.name} has no valid license")

    def rent(self, customer: Customer, item_id: int, start: date, days: int, pricing: PricingEngine) -> RentalContract:
        item = self._inventory.find(item_id)
        self.check_eligibility(customer, item, start, days)
        item.mark_rented()
        deposit = Deposit(customer, item.category.deposit())
        deposit.hold()
        contract = RentalContract(len(self._contracts) + 1, customer, item, start, start + timedelta(days=days), pricing, deposit)
        self._contracts.append(contract)
        self._audit.record(f"RENT contract={contract.contract_id} item={item.name}")
        return contract

    def give_back(self, contract: RentalContract, returned_on: date) -> ReturnRecord:
        contract.close(returned_on)
        record = ReturnRecord(contract, returned_on, contract.item.condition.score)
        contract.item.mark_returned()
        self._audit.record(f"RETURN contract={contract.contract_id}")
        return record
