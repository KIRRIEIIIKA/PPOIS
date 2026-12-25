"""Report."""
from datetime import date
from typing import List, Optional


class Report:
    def __init__(self, title: str, generated_on: date, lines: Optional[List[str]] = None) -> None:
        self._title = title
        self._generated_on = generated_on
        self._lines = lines if lines is not None else list()

    @property
    def title(self) -> str:
        return self._title

    @property
    def generated_on(self) -> date:
        return self._generated_on

    @property
    def lines(self) -> List[str]:
        return self._lines.copy()

    def add_line(self, line: str) -> None:
        self._lines.append(line)

    def render(self) -> str:
        header = f"{self._title} ({self._generated_on})"
        return "\n".join([header] + self._lines)
