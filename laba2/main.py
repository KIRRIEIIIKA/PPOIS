"""Entry point of the rental console application."""
from datetime import date

from cli.rental_menu import RentalMenu
from cli.rental_system import RentalSystem


def main() -> None:
    RentalMenu(RentalSystem(date.today())).run()


if __name__ == "__main__":
    main()
