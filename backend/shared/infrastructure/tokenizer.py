import json
from typing import cast

from pyseto import DecryptError, Key, Paseto, VerifyError

from backend.config import Config
from backend.shared.application.security import AuthTokenizer
from backend.shared.errors import UnauthorizedError


class PasetoAuthTokenizer(AuthTokenizer):
    def __init__(self, config: Config) -> None:
        self.paseto = Paseto(exp=config.auth_token_ttl)
        self.key = Key.new(4, "local", config.auth_token_key.encode())

    def make_token(self, user_id: str) -> str:
        return self.paseto.encode(
            self.key,
            {"sub": user_id, "token_type": "user"},
        ).decode()

    def parse_token(self, token: str) -> str:
        try:
            decoded_token = self.paseto.decode(self.key, token)
        except (ValueError, DecryptError, VerifyError) as e:
            raise UnauthorizedError from e
        payload = json.loads(decoded_token.payload.decode())
        if payload.get("token_type") != "user":
            raise UnauthorizedError

        sub = payload.get("sub")
        if not sub:
            raise UnauthorizedError
        return sub
