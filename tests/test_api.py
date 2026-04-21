import uuid

from httpx import AsyncClient

from tests.conftest import AUTHOR_1_ID, AUTHOR_1_NAME, AUTHOR_2_ID, AUTHOR_2_NAME



class TestCreateAuthor:
    async def test_returns_201(self, client: AsyncClient):
        response = await client.post("/authors/", json={"name": "Антон Чехов"})
        assert response.status_code == 201

    async def test_returns_id_and_name(self, client: AsyncClient):
        response = await client.post("/authors/", json={"name": "Антон Чехов"})
        data = response.json()
        assert "id" in data
        assert data["name"] == "Антон Чехов"

    async def test_empty_name_returns_422(self, client: AsyncClient):
        response = await client.post("/authors/", json={"name": "   "})
        assert response.status_code == 422


class TestGetAuthor:
    async def test_returns_author_with_books(self, client: AsyncClient):
        response = await client.get(f"/authors/{AUTHOR_1_ID}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == str(AUTHOR_1_ID)
        assert data["name"] == AUTHOR_1_NAME
        assert isinstance(data["books"], list)

    async def test_nonexistent_returns_404(self, client: AsyncClient):
        response = await client.get(f"/authors/{uuid.uuid4()}")
        assert response.status_code == 404

    async def test_includes_created_book(self, client: AsyncClient):
        await client.post("/books/", json={
            "title": "Война и мир",
            "genre": "Роман",
            "authors": [str(AUTHOR_1_ID)],
        })
        response = await client.get(f"/authors/{AUTHOR_1_ID}")
        data = response.json()
        assert len(data["books"]) == 1
        assert data["books"][0]["title"] == "Война и мир"



class TestCreateBook:
    async def test_returns_201(self, client: AsyncClient):
        response = await client.post("/books/", json={
            "title": "Война и мир",
            "genre": "Роман",
            "authors": [str(AUTHOR_1_ID)],
        })
        assert response.status_code == 201

    async def test_returns_correct_fields(self, client: AsyncClient):
        response = await client.post("/books/", json={
            "title": "Война и мир",
            "genre": "Роман",
            "authors": [str(AUTHOR_1_ID)],
        })
        data = response.json()
        assert "id" in data
        assert data["title"] == "Война и мир"
        assert data["genre"] == "Роман"
        assert len(data["authors"]) == 1
        assert data["authors"][0]["id"] == str(AUTHOR_1_ID)
        assert data["authors"][0]["name"] == AUTHOR_1_NAME

    async def test_multiple_authors(self, client: AsyncClient):
        response = await client.post("/books/", json={
            "title": "Совместный труд",
            "genre": "Проза",
            "authors": [str(AUTHOR_1_ID), str(AUTHOR_2_ID)],
        })
        assert response.status_code == 201
        assert len(response.json()["authors"]) == 2

    async def test_nonexistent_author_returns_404(self, client: AsyncClient):
        response = await client.post("/books/", json={
            "title": "Призрак",
            "genre": "Мистика",
            "authors": [str(uuid.uuid4())],
        })
        assert response.status_code == 404

    async def test_duplicate_authors_returns_422(self, client: AsyncClient):
        response = await client.post("/books/", json={
            "title": "Дубликат",
            "genre": "Проза",
            "authors": [str(AUTHOR_1_ID), str(AUTHOR_1_ID)],
        })
        assert response.status_code == 422

    async def test_no_authors_returns_422(self, client: AsyncClient):
        response = await client.post("/books/", json={
            "title": "Без автора",
            "genre": "Проза",
            "authors": [],
        })
        assert response.status_code == 422



class TestGetBooks:
    async def test_returns_list(self, client: AsyncClient):
        response = await client.get("/books/")
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    async def test_created_book_appears(self, client: AsyncClient):
        await client.post("/books/", json={
            "title": "Преступление и наказание",
            "genre": "Роман",
            "authors": [str(AUTHOR_2_ID)],
        })
        response = await client.get("/books/")
        titles = [b["title"] for b in response.json()]
        assert "Преступление и наказание" in titles



class TestGetBook:
    async def test_returns_book_with_authors(self, client: AsyncClient):
        create = await client.post("/books/", json={
            "title": "Идиот",
            "genre": "Роман",
            "authors": [str(AUTHOR_2_ID)],
        })
        book_id = create.json()["id"]

        response = await client.get(f"/books/{book_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Идиот"
        assert data["authors"][0]["name"] == AUTHOR_2_NAME

    async def test_nonexistent_returns_404(self, client: AsyncClient):
        response = await client.get(f"/books/{uuid.uuid4()}")
        assert response.status_code == 404



class TestUpdateBook:
    async def _create_book(self, client: AsyncClient) -> dict:
        response = await client.post("/books/", json={
            "title": "Черновик",
            "genre": "Драма",
            "authors": [str(AUTHOR_1_ID)],
        })
        return response.json()

    async def test_updates_all_fields(self, client: AsyncClient):
        book = await self._create_book(client)

        response = await client.put(f"/books/{book['id']}", json={
            "title": "Финал",
            "genre": "Комедия",
            "authors": [str(AUTHOR_2_ID)],
        })
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Финал"
        assert data["genre"] == "Комедия"
        assert len(data["authors"]) == 1
        assert data["authors"][0]["id"] == str(AUTHOR_2_ID)

    async def test_persists_changes(self, client: AsyncClient):
        book = await self._create_book(client)

        await client.put(f"/books/{book['id']}", json={
            "title": "Сохранённое",
            "genre": "Ужасы",
            "authors": [str(AUTHOR_1_ID), str(AUTHOR_2_ID)],
        })

        response = await client.get(f"/books/{book['id']}")
        data = response.json()
        assert data["title"] == "Сохранённое"
        assert len(data["authors"]) == 2

    async def test_nonexistent_book_returns_404(self, client: AsyncClient):
        response = await client.put(f"/books/{uuid.uuid4()}", json={
            "title": "Призрак",
            "genre": "Мистика",
            "authors": [str(AUTHOR_1_ID)],
        })
        assert response.status_code == 404

    async def test_nonexistent_author_returns_404(self, client: AsyncClient):
        book = await self._create_book(client)

        response = await client.put(f"/books/{book['id']}", json={
            "title": "Плохой автор",
            "genre": "Проза",
            "authors": [str(uuid.uuid4())],
        })
        assert response.status_code == 404

    async def test_no_authors_returns_422(self, client: AsyncClient):
        book = await self._create_book(client)

        response = await client.put(f"/books/{book['id']}", json={
            "title": "Без авторов",
            "genre": "Проза",
            "authors": [],
        })
        assert response.status_code == 422

    async def test_duplicate_authors_returns_422(self, client: AsyncClient):
        book = await self._create_book(client)

        response = await client.put(f"/books/{book['id']}", json={
            "title": "Дубли",
            "genre": "Проза",
            "authors": [str(AUTHOR_1_ID), str(AUTHOR_1_ID)],
        })
        assert response.status_code == 422
