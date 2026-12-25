from datetime import date

import pytest

from rental.accessory import Accessory
from rental.bicycle import Bicycle
from rental.camping_gear import CampingGear
from rental.contact_info import ContactInfo
from rental.exceptions import ItemNotAvailableException, ItemNotFoundException
from rental.inventory import Inventory
from rental.maintenance_record import MaintenanceRecord
from rental.mechanic import Mechanic
from rental.power_tool import PowerTool
from rental.storage_location import StorageLocation
from rental.supplier import Supplier


def test_category(car_category):
    assert car_category.weekly_rate() == 315.0
    assert car_category.deposit() == 105.0


def test_condition_and_item(car):
    assert car.is_rentable() and car.daily_rate() == 50.0
    car.mark_rented()
    with pytest.raises(ItemNotAvailableException):
        car.mark_rented()
    car.mark_returned()
    assert car.condition.score < 100
    assert car.condition.repair() == 100
    car.condition.degrade(100)
    assert not car.condition.is_acceptable()


def test_vehicle_and_car(car):
    assert car.drive(10000) == 10000 and car.needs_service()
    car.record_service()
    assert not car.needs_service()
    car.fuel_level = 5.0
    assert car.is_fuel_low()
    assert car.refuel(500) == 100.0
    assert car.fits_passengers(5) and car.transmission() == "automatic"
    car.automatic = False
    assert car.transmission() == "manual"


def test_other_items(car_category):
    bike = Bicycle(2, "Bike", car_category, frame_size=170, gears=3)
    assert bike.suits_height(175) and bike.is_multi_speed()
    drill = PowerTool(3, "Drill", car_category, power_watts=2000, needs_training=True)
    assert drill.requires_instruction() and drill.power_class() == "heavy"
    assert PowerTool(4, "Mini", car_category, power_watts=100).power_class() == "light"
    tent = CampingGear(5, "Tent", car_category, capacity_persons=4, weight_kg=8.0)
    assert tent.fits_group(4) and tent.weight_per_person() == 2.0


def test_accessory_and_supplier():
    helmet = Accessory("helmet", 10.0, 2)
    assert helmet.reserve(2) == 20.0
    with pytest.raises(ItemNotAvailableException):
        helmet.reserve(1)
    supplier = Supplier("Acme", ContactInfo("a@a.com", "1"))
    assert supplier.deliver(helmet, 5) == 5 and supplier.delivered_names() == ["helmet"]


def test_maintenance(car):
    mechanic = Mechanic(1, "M", "mechanic", 1.0)
    record = MaintenanceRecord(1, car, mechanic, date(2026, 1, 1), 20.0)
    assert record.next_service_date() > record.performed_on
    assert record.is_due(date(2027, 1, 1)) and not record.is_due(date(2026, 1, 2))


def test_inventory(car, car_category):
    stock = Inventory(StorageLocation("small", 1))
    stock.add_item(car)
    assert stock.location.free_space() == 0
    with pytest.raises(ItemNotAvailableException):
        stock.add_item(Bicycle(9, "B", car_category))
    assert stock.find(1) is car and stock.available_items() == [car]
    assert stock.by_category("car") == [car]
    assert stock.remove_item(1) is car
    with pytest.raises(ItemNotFoundException):
        stock.find(1)
