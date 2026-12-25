"""Wiring of the domain services used by the console interface."""
from datetime import date

from rental.address import Address
from rental.blacklist import Blacklist
from rental.audit_log import AuditLog
from rental.cashier import Cashier
from rental.category import Category
from rental.customer_registry import CustomerRegistry
from rental.inventory import Inventory
from rental.manager import Manager
from rental.rental_service import RentalService
from rental.report_generator import ReportGenerator
from rental.reservation_manager import ReservationManager
from rental.storage_location import StorageLocation
from rental.tariff import Tariff
from rental.tax import Tax
from rental.pricing_engine import PricingEngine
from rental.payment_processor import PaymentProcessor

DEFAULT_STORAGE_CAPACITY = 100
DEFAULT_TAX_NAME = "VAT"
DEFAULT_CASHIER_SALARY = 1000.0
DEFAULT_MANAGER_SALARY = 2000.0


class RentalSystem:
    def __init__(self, today: date) -> None:
        self._today = today
        self._blacklist = Blacklist()
        self._registry = CustomerRegistry(self._blacklist)
        self._inventory = Inventory(StorageLocation("main", DEFAULT_STORAGE_CAPACITY))
        self._rentals = RentalService(self._registry, self._inventory, AuditLog())
        self._reservations = ReservationManager(self._inventory)
        self._reports = ReportGenerator(self._rentals)
        self._manager = Manager(1, "Head Manager", "manager", DEFAULT_MANAGER_SALARY)
        self._payments = PaymentProcessor(Cashier(2, "Main Cashier", "cashier", DEFAULT_CASHIER_SALARY))
        self._default_address = Address("Main street 1", "Minsk", "220000")

    @property
    def today(self):
        return self._today

    @property
    def blacklist(self):
        return self._blacklist

    @property
    def registry(self):
        return self._registry

    @property
    def inventory(self):
        return self._inventory

    @property
    def rentals(self):
        return self._rentals

    @property
    def reservations(self):
        return self._reservations

    @property
    def reports(self):
        return self._reports

    @property
    def manager(self):
        return self._manager

    @property
    def payments(self):
        return self._payments

    @property
    def default_address(self):
        return self._default_address

    def pricing_for(self, category: Category) -> PricingEngine:
        return PricingEngine(Tariff(category.name, category), Tax(DEFAULT_TAX_NAME))
