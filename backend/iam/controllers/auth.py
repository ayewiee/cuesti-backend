from typing import Annotated

from dishka import FromDishka
from litestar import Controller, post
from litestar.status_codes import HTTP_200_OK, HTTP_201_CREATED
from pydantic import BaseModel, StringConstraints

from backend.iam.services.auth import AuthService
from backend.shared.types import StrIdentifier

type Password = Annotated[str, StringConstraints(min_length=8)]


class RegisterRequest(BaseModel):
    username: StrIdentifier
    password: Password


class LoginRequest(BaseModel):
    username: StrIdentifier
    password: Password


class TokenResponse(BaseModel):
    token: str


class AuthController(Controller):
    path = "/auth"
    tags = ("Identity",)
    security = ()

    @post(
        "/register",
        status_code=HTTP_201_CREATED,
        summary="Register new user and obtain auth token",
    )
    async def register(
        self,
        data: RegisterRequest,
        auth_service: FromDishka[AuthService],
    ) -> TokenResponse:
        return TokenResponse(
            token=await auth_service.register(data.username, data.password),
        )

    @post(
        "/login",
        status_code=HTTP_200_OK,
        summary="Authenticate and obtain auth token",
    )
    async def login(
        self,
        data: LoginRequest,
        auth_service: FromDishka[AuthService],
    ) -> TokenResponse:
        return TokenResponse(
            token=await auth_service.login(data.username, data.password),
        )
