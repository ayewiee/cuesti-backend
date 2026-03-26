from abc import abstractmethod
from typing import Protocol

from backend.iam.domain.entities import User
from backend.iam.domain.types import UserID


class PasswordHasher(Protocol):
    @abstractmethod
    def hash(self, password: str) -> str: ...

    @abstractmethod
    def verify(self, password: str, password_hash: str) -> bool: ...


class AuthTokenizer(Protocol):
    @abstractmethod
    def make_token(self, user_id: UserID) -> str: ...

    @abstractmethod
    def parse_token(self, token: str) -> UserID: ...


class UserRepo(Protocol):
    @abstractmethod
    async def get_by_id(self, user_id: UserID) -> User: ...

    @abstractmethod
    async def find_by_id(self, user_id: UserID) -> User | None: ...

    @abstractmethod
    async def get_by_username(self, username: str) -> User: ...

    @abstractmethod
    async def find_by_username(self, username: str) -> User | None: ...

    @abstractmethod
    async def create(self, user: User) -> None: ...
