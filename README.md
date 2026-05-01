# Library API Flask

API бібліотеки на Flask + Flask-RESTful зі Swagger через Flasgger.

## Запуск локально

```bash
pip install -r requirements.txt
python main.py
```

Swagger UI: `http://localhost:5000/apidocs`

## Запуск через Docker

```bash
docker compose up --build
```

## Тести

```bash
pytest
```

## Ендпоінти

- `GET /books` — отримання всіх книг, фільтри `status`, `author`, сортування `sort_by=title|year`
- `GET /books/{book_id}` — отримання книги по ID
- `POST /books` — додавання книги
- `DELETE /books/{book_id}` — ідемпотентне видалення книги
