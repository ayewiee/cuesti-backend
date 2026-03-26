from typing import Annotated

from litestar.params import Parameter
from pydantic import StringConstraints

type StrName = Annotated[str, StringConstraints(min_length=3, max_length=100)]

IdentifierRegex = r"^[a-zA-Z0-9_-]{3,}$"
type StrIdentifier = Annotated[str, StringConstraints(pattern=IdentifierRegex)]
IdentifierParameter = Parameter(pattern=IdentifierRegex)

UUIDRegex = (
    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$"
)
UUIDParameter = Parameter(pattern=UUIDRegex)
