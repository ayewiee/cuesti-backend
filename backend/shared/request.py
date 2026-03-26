from typing import Never

from dishka import AsyncContainer
from litestar import Request
from litestar.connection import ASGIConnection
from litestar.datastructures import State
from litestar.handlers import HTTPRouteHandler


class AppState(State):
    dishka_container: AsyncContainer


type UnauthenticatedRequest = Request[Never, Never, AppState]
type UnauthenticatedConnection = ASGIConnection[
    HTTPRouteHandler,
    Never,  # UserT
    Never,  # AuthT
    AppState,
]
