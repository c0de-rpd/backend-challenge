# Library API — Тестовое задание

## Описание

Реализуйте REST API для управления библиотекой книг и авторов.

## Стек

- Python 3.12, FastAPI, SQLAlchemy 2.0 (async), PostgreSQL, Alembic, Docker

## Что дано

- Инфраструктура: Docker, docker-compose, Alembic, фабрика сессий (`session_factory`)
- Модель `Author` с миграцией
- Pydantic-схемы запросов и ответов
- Роутеры с сигнатурами эндпоинтов
- Абстрактные классы: `AbstractUoW`, `AbstractBookRepo`, `AbstractAuthorRepo`
- Базовый класс исключений `AppException` с глобальным обработчиком
- Тесты

## Что нужно реализовать

1. Модель `Book` со связью many-to-many с `Author` + миграция
2. Репозитории `AuthorRepository` и `BookRepository` (наследуя абстрактные классы)
3. `UnitOfWork` (наследуя `AbstractUoW`)
4. Сервисы `AuthorService` и `BookService`
5. Подключение сервисов к роутерам (dependency injection)
6. Доменные исключения (наследники `AppException`)

## API

### POST /api/authors/

Создать автора.

- **Request:** `{ "name": "string" }`
- **Response (201):** `{ "id": "uuid", "name": "string" }`
- **422** — пустое имя

### GET /api/authors/{id}

Получить автора с его книгами.

- **Response (200):** `{ "id": "uuid", "name": "string", "books": [{ "id": "uuid", "title": "string", "genre": "string" }] }`
- **404** — автор не найден

### POST /api/books/

Создать книгу.

- **Request:** `{ "title": "string", "genre": "string", "authors": ["uuid"] }`
- **Response (201):** `{ "id": "uuid", "title": "string", "genre": "string", "authors": [{ "id": "uuid", "name": "string" }] }`
- **404** — автор не найден
- **422** — список авторов пуст или содержит дубликаты

### GET /api/books/

Получить все книги.

- **Response (200):** массив книг

### GET /api/books/{id}

Получить книгу по ID.

- **Response (200):** книга с авторами
- **404** — книга не найдена

### PUT /api/books/{id}

Полное обновление книги.

- **Request:** `{ "title": "string", "genre": "string", "authors": ["uuid"] }`
- **Response (200):** обновлённая книга с авторами
- **404** — книга или автор не найдены
- **422** — список авторов пуст или содержит дубликаты

## Требования к архитектуре

- Сервисы должны быть **stateless** и создаваться **один раз** при старте приложения
- `UnitOfWork` должен реализовывать протокол `AbstractUoW`
- Бизнес-логика **не должна зависеть** от транспортного слоя (HTTP)
- Допускается использование DI-библиотек (`dishka`, `dependency-injector`) или встроенного `FastAPI Depends`

## Запуск

```bash
docker-compose up --build
```

Приложение: http://localhost:8099
Swagger: http://localhost:8099/docs

## Генерация миграций

```bash
docker-compose run --rm tz-app uv run alembic revision --autogenerate -m "description"
```

## Запуск тестов

```bash
docker-compose --profile test run --build --rm tz-tests
```
