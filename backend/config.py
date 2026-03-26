import fuente
from fuente.sources.dotenv import DotenvSource
from fuente.sources.env import EnvSource
from fuente.sources.yaml import YamlSource
from pydantic import BaseModel


class Config(BaseModel):
    database_url: str
    auth_token_key: str
    server_url: str
    auth_token_ttl: int = 60 * 60 * 24  # 1 day


def get_config() -> Config:
    return fuente.load(
        EnvSource(),
        DotenvSource(path=".env", prefix=""),
        config=Config,
    )
