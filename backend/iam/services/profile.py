from backend.iam.domain.entities import User
from backend.iam.domain.protocols import UserRepo
from backend.iam.domain.types import UserID


class ProfileService:
    def __init__(self, user_repo: UserRepo) -> None:
        self.user_repo = user_repo

    async def get_by_id(self, user_id: UserID) -> User:
        return await self.user_repo.get_by_id(user_id)

    async def get_by_username(self, username: str) -> User:
        return await self.user_repo.get_by_username(username)
