from datetime import date

import pytest

from rental.address import Address
from rental.audit_log import AuditLog
from rental.blacklist import Blacklist
from rental.car import Car
from rental.category import Category
from rental.contact_info import ContactInfo
from rental.customer import Customer
from rental.customer_registry import CustomerRegistry
from rental.driver_license import DriverLicense
from rental.inventory import Inventory
from rental.pricing_engine import PricingEngine
from rental.rental_service import RentalService
from rental.storage_location import StorageLocation
from rental.tariff import Tariff
from rental.tax import Tax

TODAY = date(2026, 1, 10)


@pytest.fixture
def today():
    return TODAY


@pytest.fixture
def address():
    return Address("Main street 1", "Minsk", "220000")


@pytest.fixture
def customer(address):
    license_ = DriverLicense("LIC12345", "Ann", date(2030, 1, 1), "B")
    return Customer(1, "Ann", date(1990, 5, 5), ContactInfo("ann@mail.com", "+375291234567"), address, license_)


@pytest.fixture
def car_category():
    return Category("car", 50.0, requires_license=True)


@pytest.fixture
def car(car_category):
    return Car(1, "Golf", car_category, plate="1234AB")


@pytest.fixture
def pricing(car_category):
    return PricingEngine(Tariff("std", car_category), Tax("VAT"))


@pytest.fixture
def blacklist():
    return Blacklist()


@pytest.fixture
def inventory(car):
    stock = Inventory(StorageLocation("main", 5))
    stock.add_item(car)
    return stock


@pytest.fixture
def service(customer, inventory, blacklist):
    registry = CustomerRegistry(blacklist)
    registry.register(customer, TODAY)
    return RentalService(registry, inventory, AuditLog())
