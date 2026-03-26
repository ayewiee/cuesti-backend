import structlog
from dishka.integrations.litestar import DishkaRouter, setup_dishka
from litestar import Litestar
from litestar.exceptions import ValidationException
from litestar.logging import StructLoggingConfig
from litestar.middleware import DefineMiddleware
from litestar.middleware.logging import LoggingMiddlewareConfig
from litestar.openapi import OpenAPIConfig
from litestar.openapi.plugins import ScalarRenderPlugin, SwaggerRenderPlugin, YamlRenderPlugin
from litestar.openapi.spec import Server, Components, SecurityScheme
from litestar.plugins.prometheus import PrometheusConfig, PrometheusController
from litestar.plugins.pydantic import PydanticPlugin
from litestar.plugins.structlog import StructlogPlugin, StructlogConfig
from structlog.typing import Processor

from backend.di import make_container
from backend.iam.controllers import AuthController, ProfileController
from backend.iam.middlewares import AuthenticationMiddleware
from backend.shared.controllers.healthcheck import HealthcheckController
from backend.shared.error_handlers import handle_application_error, handle_validation_error
from backend.shared.errors import BaseApplicationError

PROMETHEUS_CONFIG = PrometheusConfig(
    group_path=True,
    exclude=["/metrics", "/docs", "/api/v1/health", "/api/v1/ready"],
    exclude_unhandled_paths=True,
    buckets=[0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0, 10.0],
)

STRUCTLOG_PROCESSORS: list[Processor] = [
    structlog.contextvars.merge_contextvars,
    structlog.processors.add_log_level,
    structlog.processors.StackInfoRenderer(),
    structlog.processors.TimeStamper(
        fmt="%Y-%m-%d %H:%M:%S",
        utc=False,
    ),
    structlog.dev.ConsoleRenderer(
        exception_formatter=structlog.dev.plain_traceback,
    ),
]


def get_controllers() -> list[type]:
    controllers: list[type] = [
        HealthcheckController,
        AuthController,
        ProfileController,
    ]
    return controllers

STRUCTLOG_CONFIG = StructlogConfig(
    structlog_logging_config=StructLoggingConfig(
        processors=STRUCTLOG_PROCESSORS,
        logger_factory=structlog.PrintLoggerFactory(),
        log_exceptions="always",
        disable_stack_trace={400, 401, 403, 404, 405, 409},
    ),
    middleware_logging_config=LoggingMiddlewareConfig(
        exclude=["/docs", "/metrics"],
        request_log_fields=("method", "path", "query", "path_params"),
    ),
)


def create_app(
    *,
    debug: bool = False,
    rollback_transactions: bool = False,
) -> Litestar:
    app = Litestar(
        route_handlers=[
            DishkaRouter("/api/v1", route_handlers=get_controllers()),
            PrometheusController,
        ],
        openapi_config=OpenAPIConfig(
            title="cuesti backend API",
            version="0.1.0",
            path="/docs",
            servers=[Server(url="", description="Current server")],
            components=Components(
                security_schemes={
                    "User": SecurityScheme(
                        type="http",
                        scheme="bearer",
                        description="User token from /auth/login or /auth/register",
                    ),
                },
            ),
            security=[{"User": []}],
            render_plugins=[
                ScalarRenderPlugin(path="/"),
                SwaggerRenderPlugin(path="/swagger"),
                YamlRenderPlugin(path="/openapi.yaml"),
            ],
        ),
        exception_handlers={
            BaseApplicationError: handle_application_error,
            ValidationException: handle_validation_error,
        },
        middleware=[
            PROMETHEUS_CONFIG.middleware,
            DefineMiddleware(
                AuthenticationMiddleware,
                exclude=[
                    "/auth/login",
                    "/auth/register",
                    "/docs",
                    "/health",
                    "/metrics",
                    "/ready",
                ],
            ),
        ],
        debug=debug,
        plugins=[
            StructlogPlugin(config=STRUCTLOG_CONFIG),
            PydanticPlugin(),
        ],
    )

    container = make_container(rollback_transactions=rollback_transactions)
    setup_dishka(container, app)
    app.state.dishka_container = container

    return app