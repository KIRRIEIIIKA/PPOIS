import importlib
import inspect
import pkgutil

import pytest

import rental
from rental.accessory import Accessory
from rental.customer import Customer
from rental.inventory import Inventory
from rental.storage_location import StorageLocation


def domain_classes():
    for module_info in pkgutil.iter_modules(rental.__path__):
        module = importlib.import_module(f"rental.{module_info.name}")
        for _, cls in inspect.getmembers(module, inspect.isclass):
            if cls.__module__ == module.__name__:
                yield cls


def test_every_field_is_private_behind_a_property():
    checked = 0
    for cls in domain_classes():
        for name, prop in vars(cls).items():
            if isinstance(prop, property):
                instance = object.__new__(cls)
                marker = []
                setattr(instance, "_" + name, marker)
                assert prop.fget(instance) == marker
                checked += 1
    assert checked >= 150


def test_properties_are_read_only():
    accessory = Accessory("Helmet", 5.0, 3)
    assert accessory.stock == 3 and "_stock" in vars(accessory) and "stock" not in vars(accessory)
    with pytest.raises(AttributeError):
        accessory.stock = 100
    accessory.reserve(1)
    assert accessory.stock == 2


def test_writable_property_and_collection_copies(customer):
    customer.blacklisted = True
    assert customer.blacklisted is True and isinstance(customer, Customer)
    inventory = Inventory(StorageLocation("main", 10))
    inventory.items[1] = object()
    assert inventory.items == {}
