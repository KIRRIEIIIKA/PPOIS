from datetime import date, timedelta

import pytest

from rental.audit_log import AuditLog
from rental.branch import Branch
from rental.card import Card
from rental.cashier import Cashier
from rental.damage_assessor import DamageAssessor
from rental.damage_report import DamageReport
from rental.deposit import Deposit
from rental.employee import Employee
from rental.exceptions import (BlacklistedCustomerException, ContractException, CustomerNotFoundException,
                               InvalidLicenseException, InvalidRentalPeriodException, ReservationException,
                               RentalLimitExceededException)
from rental.insurance import Insurance
from rental.loyalty_service import LoyaltyService
from rental.maintenance_scheduler import MaintenanceScheduler
from rental.manager import Manager
from rental.mechanic import Mechanic
from rental.notification_service import NotificationService
from rental.payment_processor import PaymentProcessor
from rental.report import Report
from rental.report_generator import ReportGenerator
from rental.reservation import Reservation
from rental.reservation_manager import ReservationManager
from rental.review import Review
from rental.shift import Shift
from rental.waitlist import Waitlist


def test_reservation(customer, car, today):
    first = Reservation(1, customer, car, today, today + timedelta(days=3))
    second = Reservation(2, customer, car, today + timedelta(days=2), today + timedelta(days=4))
    assert first.duration_days() == 3 and first.overlaps(second)
    first.confirm()
    assert first.status == "confirmed"
    first.cancel()
    assert first.status == "cancelled"
    with pytest.raises(ReservationException):
        Reservation(3, customer, car, today, today).confirm()


def test_reservation_manager(customer, inventory, today):
    manager = ReservationManager(inventory)
    booking = manager.reserve(customer, 1, today, today + timedelta(days=2))
    assert manager.reservations_of(customer) == [booking]
    with pytest.raises(ReservationException):
        manager.reserve(customer, 1, today, today + timedelta(days=1))
    manager.cancel(booking.reservation_id)
    assert manager.active_reservations() == []
    with pytest.raises(ReservationException):
        manager.cancel(99)


def test_rent_and_return(service, customer, pricing, today):
    contract = service.rent(customer, 1, today, 3, pricing)
    assert contract.rental_days() == 3 and contract.is_active() and contract.deposit.held
    assert contract.total_price() == 180.0
    late_day = today + timedelta(days=5)
    assert contract.is_overdue(late_day) and contract.days_late(late_day) == 2
    record = service.give_back(contract, late_day)
    assert record.is_late() and record.days_late() == 2 and record.is_damaged() is False
    with pytest.raises(ContractException):
        service.give_back(contract, late_day)
    assert not contract.is_overdue(late_day)


def test_rent_validation(service, customer, pricing, today, blacklist):
    with pytest.raises(InvalidRentalPeriodException):
        service.rent(customer, 1, today, 100, pricing)
    customer.license = None
    with pytest.raises(InvalidLicenseException):
        service.rent(customer, 1, today, 2, pricing)
    blacklist.add(customer, "late")
    with pytest.raises(BlacklistedCustomerException):
        service.rent(customer, 1, today, 2, pricing)


def test_rent_limit(service, customer, pricing, today, car_category):
    from rental.category import Category
    from rental.rental_item import RentalItem
    service.inventory.items.clear()
    for item_id in range(1, 5):
        service.inventory.add_item(RentalItem(item_id, "tool", Category("tool", 5.0)))
    for item_id in range(1, 4):
        service.rent(customer, item_id, today, 1, pricing)
    with pytest.raises(RentalLimitExceededException):
        service.rent(customer, 4, today, 1, pricing)


def test_registry(service, customer):
    with pytest.raises(CustomerNotFoundException):
        service.registry.find(99)
    assert service.registry.remove(customer.customer_id) is customer


def test_reports(service, customer, pricing, today):
    contract = service.rent(customer, 1, today, 1, pricing)
    generator = ReportGenerator(service)
    assert generator.total_revenue() == contract.total_price()
    assert "Contract 1" in generator.revenue_report(today).render()
    later = today + timedelta(days=3)
    assert "2 days late" in generator.overdue_report(later).render()
    assert generator.overdue_report(today).lines == []


def test_payment_processor_and_notifications(customer, today, service, pricing):
    processor = PaymentProcessor(Cashier(1, "C", "cashier", 1.0))
    card = Card("1234567812345678", customer, 100.0, today)
    payment = processor.pay(customer, card, 40.0)
    assert processor.total_collected() == 40.0 and processor.cashier.processed_payments == 1
    assert processor.issue_receipt(payment, today).is_paid()
    assert processor.refund(payment, 10.0, Manager(2, "M", "manager", 1.0)) == 10.0
    notifier = NotificationService()
    contract = service.rent(customer, 1, today, 1, pricing)
    assert notifier.remind_overdue(contract, today) is None
    note = notifier.remind_overdue(contract, today + timedelta(days=2))
    assert notifier.notifications_for(customer) == [note] and "Golf" in note.formatted()


def test_loyalty_service(customer):
    loyalty = LoyaltyService()
    assert loyalty.discount_for(customer).percent == 0
    assert loyalty.award(customer, 600) == 600
    assert loyalty.discount_for(customer).percent == 10


def test_damage_and_maintenance(customer, car, today):
    assessor = DamageAssessor(Manager(1, "M", "manager", 1.0))
    report = assessor.assess(car, customer, "scratch", 600.0)
    deposit = Deposit(customer, 300.0)
    assert report.is_major() and assessor.major_reports() == [report]
    assert assessor.settle(report, deposit, Insurance("full", 1.0, 1000.0)) == 0.0
    assert assessor.settle(report, deposit, None) == 300.0
    scheduler = MaintenanceScheduler(Mechanic(2, "Mech", "mechanic", 1.0))
    record = scheduler.service(car, today, 40.0)
    assert scheduler.total_cost() == 40.0 and scheduler.mechanic.serviced_items == 1
    assert scheduler.due_records(today + timedelta(days=365)) == [record]
    assert isinstance(report, DamageReport)


def test_small_classes(customer, car, today, address, inventory):
    assert Review(customer, car, 5).is_positive() and not Review(customer, car, 9).is_valid()
    log = AuditLog()
    log.record("RENT 1")
    assert log.count() == 1 and log.entries_containing("RENT") == ["RENT 1"]
    waitlist = Waitlist(car)
    assert waitlist.join(customer) == 1 and waitlist.join(customer) == 1
    assert waitlist.next_customer() is customer and waitlist.next_customer() is None
    report = Report("T", today)
    report.add_line("x")
    assert report.render() == f"T ({today})\nx"
    shift = Shift(Employee(1, "E", "clerk", 1.0), today, 10.0)
    assert shift.overtime_hours() == 2.0 and shift.pay(10.0) == 110.0
    branch = Branch("B", address, inventory)
    assert branch.hire(Employee(1, "E", "clerk", 100.0)) == 1
    assert branch.total_payroll() == 100.0 and branch.staff_names() == ["E"]
    branch.dismiss(1)
    assert branch.staff == [] and date(2026, 1, 1) < today
