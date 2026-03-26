from dishka import Provider, Scope, provide

from backend.config import Config
from backend.shared.application.security import AuthTokenizer, PasswordHasher
from backend.shared.infrastructure.password_hasher import Argon2PasswordHasher
from backend.shared.infrastructure.tokenizer import PasetoAuthTokenizer


class SharedSecurityProvider(Provider):
    scope = Scope.APP

    @provide
    def password_hasher(self) -> PasswordHasher:
        return Argon2PasswordHasher()

    @provide
    def auth_tokenizer(self, config: Config) -> AuthTokenizer:
        return PasetoAuthTokenizer(config)
