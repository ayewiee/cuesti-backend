from typing import Any, cast

import structlog
from litestar.types import ASGIApp, Receive, Scope, Send
from uuid_extensions import uuid7str

REQUEST_ID_HEADER = "x-request-id"


def get_request_id(scope: Scope) -> str:
    """Get request_id from scope (set by RequestIDMiddleware)."""
    return cast("dict[str, Any]", cast("object", scope)).get("request_id", "")


class RequestIDMiddleware:
    """Middleware that sets request_id from header
    or generates one and binds it to structlog context."""

    def __init__(self, app: ASGIApp) -> None:
        self._app = app

    async def __call__(
        self,
        scope: Scope,
        receive: Receive,
        send: Send,
    ) -> None:
        if scope["type"] != "http":
            await self._app(scope, receive, send)
            return

        headers = dict(scope.get("headers", []))
        request_id = (
            headers.get(REQUEST_ID_HEADER.encode(), b"")
            .decode("utf-8", errors="replace")
            .strip()
        )
        if not request_id:
            request_id = uuid7str()

        cast("dict[str, Any]", cast("object", scope))["request_id"] = request_id
        structlog.contextvars.bind_contextvars(request_id=request_id)
        try:
            await self._app(scope, receive, send)
        finally:
            structlog.contextvars.unbind_contextvars("request_id")
