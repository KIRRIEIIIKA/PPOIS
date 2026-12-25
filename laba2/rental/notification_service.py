"""NotificationService."""
from datetime import date
from typing import List, Optional
from rental.customer import Customer
from rental.notification import Notification
from rental.rental_contract import RentalContract


class NotificationService:
    def __init__(self, sent: Optional[List[Notification]] = None) -> None:
        self._sent = sent if sent is not None else list()

    @property
    def sent(self) -> List[Notification]:
        return self._sent.copy()

    def notify(self, customer: Customer, message: str, today: date) -> Notification:
        notification = Notification(customer, message, today)
        self._sent.append(notification)
        return notification

    def notifications_for(self, customer: Customer) -> List[Notification]:
        return [note for note in self._sent if note.is_for(customer)]

    def remind_overdue(self, contract: RentalContract, today: date) -> Optional[Notification]:
        if not contract.is_overdue(today):
            return None
        return self.notify(contract.customer, f"Please return {contract.item.name}", today)
