from abc import ABC, abstractmethod
from typing import Self

from src.infra.postgres.repositories.author import AbstractAuthorRepo
from src.infra.postgres.repositories.book import AbstractBookRepo


class AbstractUoW(ABC):
    books: AbstractBookRepo
    authors: AbstractAuthorRepo

    @abstractmethod
    async def __aenter__(self) -> Self: ...

    @abstractmethod
    async def __aexit__(self, exc_type: type[BaseException] | None, exc_val: BaseException | None, exc_tb: object) -> None: ...

    @abstractmethod
    async def commit(self) -> None: ...

    @abstractmethod
    async def rollback(self) -> None: ...


class UnitOfWork:
    pass
