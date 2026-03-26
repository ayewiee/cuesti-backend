from datetime import datetime

from pydantic import BaseModel

from backend.iam.domain.types import UserID
from backend.shared.types import StrIdentifier


class User(BaseModel):
    id: UserID
    username: StrIdentifier
    password_hash: str
    is_active: bool
    created_at: datetime
