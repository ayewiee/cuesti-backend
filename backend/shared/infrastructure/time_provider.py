from datetime import UTC, datetime

from backend.shared.application.time import TimeProvider


class DefaultTimeProvider(TimeProvider):
    def now(self) -> datetime:
        return datetime.now(UTC)
