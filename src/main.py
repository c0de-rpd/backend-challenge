from fastapi import FastAPI

from src.exceptions import AppException, app_exception_handler
from src.modules.authors.router import router as authors_router
from src.modules.books.router import router as books_router

app = FastAPI(title="Library API")

app.add_exception_handler(AppException, app_exception_handler)

app.include_router(authors_router, prefix="/api")
app.include_router(books_router, prefix="/api")
