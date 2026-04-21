from pydantic_settings import BaseSettings, SettingsConfigDict


class AppConfig(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env", ".env.local"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    POSTGRES_USER: str = "tz_user"
    POSTGRES_PASSWORD: str = "tz_password"
    POSTGRES_DB: str = "tz_db"
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5435

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )


config = AppConfig()
