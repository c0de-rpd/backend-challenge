from uuid import UUID

from pydantic import BaseModel, field_validator


class AuthorCreateRequest(BaseModel):
    name: str

    @field_validator("name")
    @classmethod
    def name_must_not_be_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Author name must not be empty")
        return v.strip()


class AuthorResponse(BaseModel):
    model_config = {"from_attributes": True}

    id: UUID
    name: str


class BookShort(BaseModel):
    model_config = {"from_attributes": True}

    id: UUID
    title: str
    genre: str


class AuthorWithBooksResponse(BaseModel):
    model_config = {"from_attributes": True}

    id: UUID
    name: str
    books: list[BookShort]
