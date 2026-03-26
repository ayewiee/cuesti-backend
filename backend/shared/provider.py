from collections.abc import AsyncGenerator

from dishka import FromDishka, Provider, Scope, provide
from redis.asyncio import ConnectionPool, Redis
from sqlalchemy import NullPool
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, create_async_engine

from backend.config import Config, get_config
from backend.shared.application.time import TimeProvider
from backend.shared.infrastructure.time_provider import DefaultTimeProvider


class SharedProvider(Provider):
    scope = Scope.APP

    time_provider = provide(DefaultTimeProvider, provides=TimeProvider)

    @provide
    def config(self) -> Config:
        return get_config()

    @provide
    async def alchemy_engine(
        self,
        config: FromDishka[Config],
    ) -> AsyncGenerator[AsyncEngine]:
        engine = create_async_engine(config.database_url, poolclass=NullPool)
        yield engine
        await engine.dispose()

    @provide(scope=Scope.REQUEST)
    async def alchemy_session(
        self,
        engine: FromDishka[AsyncEngine],
    ) -> AsyncGenerator[AsyncSession]:
        session = AsyncSession(engine)
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


class TransactionRollbackProvider(Provider):
    scope = Scope.APP

    @provide
    async def alchemy_session(
        self,
        engine: FromDishka[AsyncEngine],
    ) -> AsyncGenerator[AsyncSession]:
        session = AsyncSession(engine)
        try:
            yield session
        finally:
            await session.rollback()
            await session.close()
