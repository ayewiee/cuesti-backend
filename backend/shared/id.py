import re
from collections.abc import Callable
from typing import TYPE_CHECKING

from uuid_extensions import uuid7str

from backend.shared.errors import BadRequestError
from backend.shared.types import UUIDRegex


def generate_id[T](typ: type[T]) -> T:
    return typ(uuid7str())


if TYPE_CHECKING:
    def generate_id[T: str](typ: Callable[[str], T]) -> T: ...
else:

    def generate_id[T](typ: type[T]) -> T:
        return typ(uuid7str())


def ensure_id_or_400[T: str](entity_id: T) -> None:
    if not re.match(UUIDRegex, entity_id):
        msg = f"Invalid ID format: {entity_id}"
        raise BadRequestError(msg)
