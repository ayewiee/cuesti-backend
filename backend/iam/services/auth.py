from backend.iam.domain.entities import User
from backend.iam.domain.errors import InvalidCredentialsError, UsernameExistsError
from backend.iam.domain.protocols import AuthTokenizer, PasswordHasher, UserRepo
from backend.iam.domain.types import UserID
from backend.shared.id import generate_id


class AuthService:
    def __init__(
        self,
        user_repo: UserRepo,
        password_hasher: PasswordHasher,
        auth_tokenizer: AuthTokenizer,
    ) -> None:
        self.user_repo = user_repo
        self.password_hasher = password_hasher
        self.auth_tokenizer = auth_tokenizer

    async def register(self, username: str, password: str) -> str:
        existing_user = await self.user_repo.find_by_username(username)
        if existing_user is not None:
            raise UsernameExistsError

        user = User(
            id=generate_id(UserID),
            username=username,
            password_hash=self.password_hasher.hash(password),
        )
        await self.user_repo.create(user)

        return self.auth_tokenizer.make_token(user.id)

    async def login(self, username: str, password: str) -> str:
        user = await self.user_repo.find_by_username(username)
        if user is None:
            raise InvalidCredentialsError

        if not self.password_hasher.verify(
            password=password,
            password_hash=user.password_hash,
        ):
            raise InvalidCredentialsError

        return self.auth_tokenizer.make_token(user.id)
