from litestar import Request
from litestar.connection import ASGIConnection
from litestar.handlers import HTTPRouteHandler

from backend.iam.domain.types import UserID
from backend.shared.request import AppState

type UserRequest = Request[UserID, str, AppState]
type UserConnection = ASGIConnection[HTTPRouteHandler, UserID, str, AppState]
