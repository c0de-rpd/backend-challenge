from abc import ABC, abstractmethod
from typing import Any, Sequence
from uuid import UUID


class AbstractAuthorRepo(ABC):
    @abstractmethod
    async def get_by_id(self, author_id: UUID) -> Any | None: ...

    @abstractmethod
    async def get_by_ids(self, author_ids: list[UUID]) -> Sequence[Any]: ...

    @abstractmethod
    async def create(self, name: str) -> Any: ...


class AuthorRepository:
    pass
