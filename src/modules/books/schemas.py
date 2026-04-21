from uuid import UUID

from pydantic import BaseModel, field_validator


class AuthorShort(BaseModel):
    model_config = {"from_attributes": True}

    id: UUID
    name: str


class BookCreateRequest(BaseModel):
    title: str
    genre: str
    authors: list[UUID]

    @field_validator("authors")
    @classmethod
    def authors_must_not_be_empty(cls, v: list[UUID]) -> list[UUID]:
        if not v:
            raise ValueError("Book must have at least one author")
        return v


class BookUpdateRequest(BaseModel):
    title: str
    genre: str
    authors: list[UUID]

    @field_validator("authors")
    @classmethod
    def authors_must_not_be_empty(cls, v: list[UUID]) -> list[UUID]:
        if not v:
            raise ValueError("Book must have at least one author")
        return v


class BookResponse(BaseModel):
    model_config = {"from_attributes": True}

    id: UUID
    title: str
    genre: str
    authors: list[AuthorShort]
