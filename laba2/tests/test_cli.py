from datetime import date

from cli.rental_menu import RentalMenu
from cli.rental_system import RentalSystem

TODAY = date(2026, 1, 10)


def run_menu(answers):
    outputs = []
    feed = iter(answers)
    system = RentalSystem(TODAY)
    RentalMenu(system, lambda prompt: next(feed), outputs.append).run()
    return "\n".join(str(line) for line in outputs), system


def test_full_scenario():
    answers = ["1", "1", "Ann", "1990", "ann@mail.com", "+375291234567",
               "2", "5", "10", "Bike", "3", "20", "20", "Golf", "1234AB", "4",
               "5", "1", "10", "2", "6", "1", "4",
               "7", "1", "2", "3", "20", "9", "10", "8", "1", "spam", "0"]
    output, system = run_menu(answers)
    assert "Registered Ann" in output and "Contract 1" in output and "days late: 2" in output
    assert "Reservation 1 confirmed" in output and "Ann blacklisted" in output
    assert system.blacklist.is_listed(system.registry.find(1))


def test_errors_and_unknown_option():
    output, _ = run_menu(["42", "5", "7", "1", "abc", "6", "9", "0"])
    assert "Unknown option" in output and "Error:" in output


def test_system_exposes_services():
    system = RentalSystem(TODAY)
    assert system.manager.name == "Head Manager" and system.payments.cashier.name == "Main Cashier"
