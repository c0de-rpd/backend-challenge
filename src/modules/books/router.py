from uuid import UUID

from fastapi import APIRouter

from src.modules.books.schemas import (
    BookCreateRequest,
    BookResponse,
    BookUpdateRequest,
)

router = APIRouter(prefix="/books", tags=["books"])


@router.post("/", response_model=BookResponse, status_code=201)
async def create_book(data: BookCreateRequest):
    raise NotImplementedError


@router.get("/", response_model=list[BookResponse])
async def get_books():
    raise NotImplementedError


@router.get("/{book_id}", response_model=BookResponse)
async def get_book(book_id: UUID):
    raise NotImplementedError


@router.put("/{book_id}", response_model=BookResponse)
async def update_book(book_id: UUID, data: BookUpdateRequest):
    raise NotImplementedError
