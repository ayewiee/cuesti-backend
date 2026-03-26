from litestar.middleware.authentication import (
    AbstractAuthenticationMiddleware,
    AuthenticationResult,
)

from backend.iam.domain.protocols import AuthTokenizer
from backend.shared.errors import UnauthorizedError
from backend.shared.request import UnauthenticatedConnection

AUTH_HEADER_PREFIX = "Bearer "


class AuthenticationMiddleware(AbstractAuthenticationMiddleware):
    async def authenticate_request(
        self,
        connection: UnauthenticatedConnection,
    ) -> AuthenticationResult:
        auth_header = connection.headers.get("Authorization")
        if auth_header is None or not auth_header.startswith(AUTH_HEADER_PREFIX):
            raise UnauthorizedError

        tokenizer = await connection.state.dishka_container.get(AuthTokenizer)

        token = auth_header[len(AUTH_HEADER_PREFIX):]
        user_id = tokenizer.parse_token(token)
        return AuthenticationResult(user=user_id, auth=token)
