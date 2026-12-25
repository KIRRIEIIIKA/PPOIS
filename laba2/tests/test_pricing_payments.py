from datetime import timedelta

import pytest

from rental.card import Card
from rental.coupon import Coupon
from rental.deposit import Deposit
from rental.discount import Discount
from rental.exceptions import ContractException, InsufficientFundsException, InvalidCouponException
from rental.insurance import Insurance
from rental.invoice import Invoice
from rental.invoice_line import InvoiceLine
from rental.late_fee import LateFee
from rental.loyalty_card import LoyaltyCard
from rental.manager import Manager
from rental.payment import Payment
from rental.promotion import Promotion
from rental.receipt import Receipt
from rental.refund import Refund
from rental.tariff import Tariff
from rental.tax import Tax


def test_tariff_and_tax(car_category):
    tariff = Tariff("std", car_category)
    assert tariff.cost_for(8) == 365.0 and tariff.overtime_rate() == 75.0
    tax = Tax("VAT")
    assert tax.tax_for(100) == 20.0 and tax.with_tax(100) == 120.0


def test_discount_coupon_promotion(today):
    discount = Discount("d", 10, min_days=3)
    assert discount.apply(100, 3) == 90.0 and discount.apply(100, 1) == 100
    coupon = Coupon("C1", discount, today + timedelta(days=1))
    assert coupon.redeem(today) is discount
    with pytest.raises(InvalidCouponException):
        coupon.redeem(today)
    promo = Promotion("p", discount, today, today + timedelta(days=5))
    assert promo.is_active(today) and promo.remaining_days(today) == 5
    assert promo.remaining_days(today + timedelta(days=9)) == 0


def test_late_fee_and_insurance(car_category):
    assert LateFee(car_category, grace_days=1).calculate(3) == 150.0
    assert LateFee(car_category).chargeable_days(2) == 2
    plan = Insurance("basic", 5.0, 100.0)
    assert plan.premium(3) == 15.0 and plan.covers(50) and not plan.covers(500)
    assert plan.payout(500) == 100.0


def test_loyalty(customer):
    card = LoyaltyCard(1, customer)
    assert card.add_points(100) == 100 and card.tier == "silver"
    assert card.tier_discount() == 5
    card.add_points(400)
    assert card.tier == "gold" and card.tier_discount() == 10
    assert card.redeem_points(450) == 50 and card.tier == "bronze" and card.tier_discount() == 0
    with pytest.raises(InsufficientFundsException):
        card.redeem_points(1000)


def test_deposit(customer):
    deposit = Deposit(customer, 100.0)
    deposit.hold()
    assert deposit.held and deposit.forfeit(30.0) == 30.0
    assert deposit.release() == 70.0 and not deposit.held


def test_pricing_engine(pricing):
    assert pricing.base_price(2) == 100.0 and pricing.quote(2) == 120.0
    pricing.insurance = Insurance("basic", 5.0, 100.0)
    assert pricing.quote(2, Discount("d", 10)) == 118.8


def test_card_payment_refund(customer, today):
    card = Card("1234567812345678", customer, 100.0, today)
    assert card.masked_number().endswith("5678") and not card.is_expired(today)
    assert card.top_up(10) == 110.0
    payment = Payment(1, customer, card, 60.0)
    payment.execute()
    assert payment.is_completed() and card.balance == 50.0
    with pytest.raises(InsufficientFundsException):
        Payment(2, customer, card, 500.0).execute()
    assert Receipt(payment, today).is_paid() and "60.00" in Receipt(payment, today).text()
    manager = Manager(1, "M", "manager", 1.0)
    assert Refund(1, payment, 20.0, manager).process() == 20.0 and payment.status == "refunded"
    with pytest.raises(ContractException):
        Refund(2, payment, 5000.0, manager).process()


def test_invoice(customer):
    invoice = Invoice(1, customer, Tax("VAT"))
    invoice.add_line(InvoiceLine("car", 50.0, 2))
    assert invoice.subtotal() == 100.0 and invoice.total() == 120.0
    assert invoice.describe() == ["car: 100.00"]
