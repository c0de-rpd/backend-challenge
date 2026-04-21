from uuid import UUID

from fastapi import APIRouter

from src.modules.authors.schemas import (
    AuthorCreateRequest,
    AuthorResponse,
    AuthorWithBooksResponse,
)

router = APIRouter(prefix="/authors", tags=["authors"])


@router.post("/", response_model=AuthorResponse, status_code=201)
async def create_author(data: AuthorCreateRequest):
    raise NotImplementedError


@router.get("/{author_id}", response_model=AuthorWithBooksResponse)
async def get_author(author_id: UUID):
    raise NotImplementedError
