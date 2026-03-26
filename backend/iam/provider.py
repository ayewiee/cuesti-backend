from dishka import Provider, Scope, provide
from sqlalchemy.ext.asyncio import AsyncSession

from backend.config import Config
from backend.iam.domain.protocols import AuthTokenizer, PasswordHasher, UserRepo
from backend.iam.ports import AlchemyUserRepo, Argon2PasswordHasher, PasetoAuthTokenizer
from backend.iam.services import AuthService, ProfileService


class IAMProvider(Provider):
    scope = Scope.APP

    @provide
    def password_hasher(self) -> PasswordHasher:
        return Argon2PasswordHasher()

    @provide
    def auth_tokenizer(self, config: Config) -> AuthTokenizer:
        return PasetoAuthTokenizer(config)

    @provide(scope=Scope.REQUEST)
    def user_repo(self, session: AsyncSession) -> UserRepo:
        return AlchemyUserRepo(session)

    @provide(scope=Scope.REQUEST)
    def auth_service(
        self,
        user_repo: UserRepo,
        password_hasher: PasswordHasher,
        auth_tokenizer: AuthTokenizer,
    ) -> AuthService:
        return AuthService(
            user_repo=user_repo,
            password_hasher=password_hasher,
            auth_tokenizer=auth_tokenizer,
        )

    @provide(scope=Scope.REQUEST)
    def profile_service(self, user_repo: UserRepo) -> ProfileService:
        return ProfileService(user_repo=user_repo)
