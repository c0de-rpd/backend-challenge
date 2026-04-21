from abc import ABC, abstractmethod
from typing import Any, Sequence
from uuid import UUID


class AbstractBookRepo(ABC):
    @abstractmethod
    async def get_all(self) -> Sequence[Any]: ...

    @abstractmethod
    async def get_by_id(self, book_id: UUID) -> Any | None: ...

    @abstractmethod
    async def create(self, title: str, genre: str, authors: Sequence[Any]) -> Any: ...


class BookRepository:
    pass
