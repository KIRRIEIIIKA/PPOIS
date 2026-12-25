from datetime import date

import pytest

from rental.address import Address
from rental.blacklist import Blacklist
from rental.cashier import Cashier
from rental.contact_info import ContactInfo
from rental.customer import Customer
from rental.employee import Employee
from rental.exceptions import InvalidCustomerDataException
from rental.manager import Manager
from rental.mechanic import Mechanic


def test_address(address):
    assert address.is_valid()
    assert "Minsk" in address.full_address()
    assert address.same_city(Address("x", "MINSK", "1"))
    assert not Address("", "", "1").is_valid()


def test_contact_info():
    contact = ContactInfo("a@b.com", "+375291234567")
    assert contact.is_email_valid() and contact.is_phone_valid()
    assert contact.masked_phone().endswith("4567")
    assert not ContactInfo("bad", "1").is_email_valid()
    assert not ContactInfo("bad", "1").is_phone_valid()


def test_license(customer, today):
    license_ = customer.license
    assert not license_.is_expired(today)
    assert license_.days_until_expiry(today) > 0
    assert license_.allows("B") and not license_.allows("C")
    assert license_.is_number_valid()


def test_customer(customer, today, address):
    assert customer.age(today) == 35
    assert customer.age(date(2026, 5, 4)) == 35
    assert customer.is_adult(today)
    assert customer.has_valid_license(today, "B")
    assert not customer.has_valid_license(today, "C")
    customer.validate(today)
    customer.update_contact(ContactInfo("n@m.com", "1234567890"))
    customer.relocate(address)
    assert customer.contact.email == "n@m.com"


def test_customer_invalid(address, today):
    young = Customer(2, "Kid", date(2020, 1, 1), ContactInfo("k@k.com", "1"), address)
    assert not young.has_valid_license(today, "B")
    with pytest.raises(InvalidCustomerDataException):
        young.validate(today)


def test_employees():
    employee = Employee(1, "Bob", "clerk", 1000.0)
    assert employee.raise_salary(10) == 1100.0
    assert employee.monthly_pay(50.0) == 1150.0
    with pytest.raises(ValueError):
        employee.raise_salary(50)
    manager = Manager(2, "Max", "manager", 2000.0)
    assert manager.can_approve(100.0) and not manager.approve_refund(10000.0)
    assert Cashier(3, "C", "cashier", 1.0).register_payment() == 1
    assert Mechanic(4, "M", "mechanic", 1.0).register_service() == 1


def test_blacklist(customer):
    blacklist = Blacklist()
    blacklist.add(customer, "damage")
    assert blacklist.is_listed(customer) and blacklist.reason_for(customer) == "damage"
    blacklist.remove(customer)
    assert not blacklist.is_listed(customer) and blacklist.reason_for(customer) == ""
