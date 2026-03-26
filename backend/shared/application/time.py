from abc import abstractmethod
from datetime import datetime
from typing import Protocol


class TimeProvider(Protocol):
    @abstractmethod
    def now(self) -> datetime: ...
