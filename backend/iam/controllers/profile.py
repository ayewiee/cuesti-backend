from typing import Annotated

from dishka import FromDishka
from litestar import Controller, get
from litestar.dto import DTOConfig
from litestar.plugins.pydantic import PydanticDTO

from backend.iam.domain.entities import User
from backend.iam.domain.types import UserID
from backend.iam.request import UserRequest
from backend.iam.services.profile import ProfileService
from backend.shared.types import IdentifierParameter, UUIDParameter


class UserDTO(PydanticDTO[User]):
    config = DTOConfig(exclude={"password_hash", "is_active"})


class ProfileController(Controller):
    path = "/profile"
    tags = ("Identity",)

    @get("/me", dto=UserDTO, summary="Get my profile")
    async def get_me(
        self,
        request: UserRequest,
        profile_service: FromDishka[ProfileService],
    ) -> User:
        return await profile_service.get_by_id(request.user)

    @get(
        "/id/{user_id:str}",
        return_dto=UserDTO,
        summary="Get user by ID",
    )
    async def get_by_id(
        self,
        user_id: Annotated[UserID, UUIDParameter],
        profile_service: FromDishka[ProfileService],
    ) -> User:
        return await profile_service.get_by_id(user_id)

    @get(
        "/{username:str}",
        return_dto=UserDTO,
        summary="Get user by username",
    )
    async def get_by_username(
        self,
        username: Annotated[str, IdentifierParameter],
        profile_service: FromDishka[ProfileService],
    ) -> User:
        return await profile_service.get_by_username(username)
