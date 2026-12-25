"""AuditLog."""
from typing import List, Optional


class AuditLog:
    def __init__(self, entries: Optional[List[str]] = None) -> None:
        self._entries = entries if entries is not None else list()

    @property
    def entries(self) -> List[str]:
        return self._entries.copy()

    def record(self, action: str) -> None:
        self._entries.append(action)

    def count(self) -> int:
        return len(self._entries)

    def entries_containing(self, keyword: str) -> List[str]:
        return [entry for entry in self._entries if keyword in entry]
