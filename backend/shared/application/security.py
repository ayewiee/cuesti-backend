from abc import abstractmethod
from typing import Protocol


class PasswordHasher(Protocol):
    @abstractmethod
    def hash(self, password: str) -> str: ...

    @abstractmethod
    def verify(self, password: str, password_hash: str) -> bool: ...


class AuthTokenizer(Protocol):
    @abstractmethod
    def make_token(self, user_id: str) -> str: ...

    @abstractmethod
    def parse_token(self, token: str) -> str: ...
