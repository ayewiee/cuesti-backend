from dishka import AsyncContainer, Provider, make_async_container

from backend.iam.provider import IAMProvider
from backend.shared.di.security import SharedSecurityProvider
from backend.shared.provider import SharedProvider, TransactionRollbackProvider


def make_container(
    *,
    rollback_transactions: bool = False,
    extra_providers: list[Provider] | None = None,
) -> AsyncContainer:
    providers: list[Provider] = [
        SharedProvider(),
        SharedSecurityProvider(),
        IAMProvider(),
    ]

    if rollback_transactions:
        providers.append(TransactionRollbackProvider())

    if extra_providers:
        providers.extend(extra_providers)

    return make_async_container(*providers)
