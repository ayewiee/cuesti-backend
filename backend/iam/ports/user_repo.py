from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.iam.domain.entities import User
from backend.iam.domain.errors import UserNotFoundError
from backend.iam.domain.protocols import UserRepo
from backend.iam.domain.types import UserID
from backend.iam.ports.models import UserModel


def to_domain(row: UserModel) -> User:
    return User(
        id=UserID(row.id),
        username=row.username,
        password_hash=row.password_hash,
        is_active=row.is_active,
        created_at=row.created_at,
    )


def to_model(user: User) -> UserModel:
    return UserModel(
        id=user.id,
        username=user.username,
        password_hash=user.password_hash,
        is_active=user.is_active,
    )


class AlchemyUserRepo(UserRepo):
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_id(self, user_id: UserID) -> User:
        user = await self.find_by_id(user_id)
        if user is None:
            raise UserNotFoundError

        return user

    async def find_by_id(self, user_id: UserID) -> User | None:
        result = await self.session.execute(
            select(UserModel).where(UserModel.id == user_id),
        )
        row = result.scalar_one_or_none()
        return to_domain(row) if row is not None else None

    async def get_by_username(self, username: str) -> User:
        user = await self.find_by_username(username)
        if user is None:
            raise UserNotFoundError

        return user

    async def find_by_username(self, username: str) -> User | None:
        result = await self.session.execute(
            select(UserModel).where(UserModel.username == username),
        )
        row = result.scalar_one_or_none()
        return to_domain(row) if row is not None else None

    async def create(self, user: User) -> None:
        self.session.add(to_model(user))
        await self.session.flush()
