"""Console menu for the rental system."""
from datetime import date, timedelta
from typing import Callable

from cli.rental_system import RentalSystem
from rental.category import Category
from rental.contact_info import ContactInfo
from rental.customer import Customer
from rental.driver_license import DriverLicense
from rental.exceptions.rental_exception import RentalException
from rental.car import Car
from rental.bicycle import Bicycle

EXIT_CHOICE = "0"
DEFAULT_LICENSE_YEARS = 5
DAYS_IN_YEAR = 365
DEFAULT_LICENSE_CATEGORY = "B"
MENU_TEXT = """
1. Register customer
2. Add bicycle
3. Add car
4. List available items
5. Rent item
6. Return item
7. Reserve item
8. Blacklist customer
9. Revenue report
10. Overdue report
0. Exit"""


class RentalMenu:
    def __init__(self, system: RentalSystem, read: Callable[[str], str] = input, write: Callable[[str], None] = print) -> None:
        self._system = system
        self._read = read
        self._write = write
        self._handlers = {
            "1": self.register_customer, "2": self.add_bicycle, "3": self.add_car, "4": self.list_items,
            "5": self.rent_item, "6": self.return_item, "7": self.reserve_item, "8": self.blacklist_customer,
            "9": self.revenue_report, "10": self.overdue_report,
        }

    def run(self) -> None:
        choice = ""
        while choice != EXIT_CHOICE:
            self._write(MENU_TEXT)
            choice = self._read("Choose: ").strip()
            self.dispatch(choice)

    def dispatch(self, choice: str) -> None:
        handler = self._handlers.get(choice)
        if handler is None:
            if choice != EXIT_CHOICE:
                self._write("Unknown option")
            return
        try:
            handler()
        except (RentalException, ValueError) as error:
            self._write(f"Error: {error}")

    def ask_int(self, prompt: str) -> int:
        return int(self._read(prompt))

    def register_customer(self) -> None:
        customer_id = self.ask_int("Customer id: ")
        name = self._read("Name: ")
        birth_year = self.ask_int("Birth year: ")
        email = self._read("Email: ")
        expiry = self._system.today + timedelta(days=DAYS_IN_YEAR * DEFAULT_LICENSE_YEARS)
        license_ = DriverLicense(f"LIC{customer_id:06d}", name, expiry, DEFAULT_LICENSE_CATEGORY)
        contact = ContactInfo(email, self._read("Phone: "))
        customer = Customer(customer_id, name, date(birth_year, 1, 1), contact, self._system.default_address, license_)
        self._system.registry.register(customer, self._system.today)
        self._write(f"Registered {name}")

    def add_bicycle(self) -> None:
        category = Category("bicycle", float(self._read("Daily rate: ")))
        bicycle = Bicycle(self.ask_int("Item id: "), self._read("Name: "), category)
        self._system.inventory.add_item(bicycle)
        self._write(f"Added {bicycle.name}")

    def add_car(self) -> None:
        category = Category("car", float(self._read("Daily rate: ")), requires_license=True)
        car = Car(self.ask_int("Item id: "), self._read("Name: "), category, plate=self._read("Plate: "))
        self._system.inventory.add_item(car)
        self._write(f"Added {car.name}")

    def list_items(self) -> None:
        for item in self._system.inventory.available_items():
            self._write(f"{item.item_id}: {item.name} ({item.daily_rate():.2f}/day)")

    def rent_item(self) -> None:
        customer = self._system.registry.find(self.ask_int("Customer id: "))
        item = self._system.inventory.find(self.ask_int("Item id: "))
        days = self.ask_int("Days: ")
        pricing = self._system.pricing_for(item.category)
        contract = self._system.rentals.rent(customer, item.item_id, self._system.today, days, pricing)
        self._write(f"Contract {contract.contract_id}, price {contract.total_price():.2f}")

    def return_item(self) -> None:
        contract_id = self.ask_int("Contract id: ")
        contract = self._system.rentals.find_contract(contract_id)
        returned_on = self._system.today + timedelta(days=self.ask_int("Days since rental start: "))
        record = self._system.rentals.give_back(contract, returned_on)
        self._write(f"Returned, days late: {record.days_late()}")

    def reserve_item(self) -> None:
        customer = self._system.registry.find(self.ask_int("Customer id: "))
        start = self._system.today + timedelta(days=self.ask_int("Starts in days: "))
        end = start + timedelta(days=self.ask_int("Duration days: "))
        booking = self._system.reservations.reserve(customer, self.ask_int("Item id: "), start, end)
        self._write(f"Reservation {booking.reservation_id} confirmed")

    def blacklist_customer(self) -> None:
        customer = self._system.registry.find(self.ask_int("Customer id: "))
        self._system.blacklist.add(customer, self._read("Reason: "))
        self._write(f"{customer.name} blacklisted")

    def revenue_report(self) -> None:
        self._write(self._system.reports.revenue_report(self._system.today).render())

    def overdue_report(self) -> None:
        self._write(self._system.reports.overdue_report(self._system.today).render())
