
def book_payload(title="Clean Code", author="Robert C. Martin", year=2008, status="available"):
    return {
        "title": title,
        "author": author,
        "description": "Programming book",
        "status": status,
        "year": year,
    }


def test_create_book(client):
    response = client.post("/books", json=book_payload())
    assert response.status_code == 201
    assert response.json["id"]
    assert response.json["title"] == "Clean Code"


def test_create_book_validation_error(client):
    response = client.post("/books", json={"title": ""})
    assert response.status_code == 400
    assert "errors" in response.json


def test_get_all_books(client):
    client.post("/books", json=book_payload())
    response = client.get("/books")
    assert response.status_code == 200
    assert len(response.json) == 1


def test_get_book_by_id(client):
    created = client.post("/books", json=book_payload()).json
    response = client.get(f"/books/{created['id']}")
    assert response.status_code == 200
    assert response.json["id"] == created["id"]


def test_get_book_not_found(client):
    response = client.get("/books/not-existing-id")
    assert response.status_code == 404


def test_delete_book_is_idempotent(client):
    created = client.post("/books", json=book_payload()).json
    first = client.delete(f"/books/{created['id']}")
    second = client.delete(f"/books/{created['id']}")
    assert first.status_code == 204
    assert second.status_code == 204


def test_filter_by_status(client):
    client.post("/books", json=book_payload(status="available"))
    client.post("/books", json=book_payload(title="Book 2", status="borrowed"))
    response = client.get("/books?status=borrowed")
    assert response.status_code == 200
    assert len(response.json) == 1
    assert response.json[0]["status"] == "borrowed"


def test_filter_by_author(client):
    client.post("/books", json=book_payload(author="Author A"))
    client.post("/books", json=book_payload(title="Book B", author="Author B"))
    response = client.get("/books?author=Author A")
    assert response.status_code == 200
    assert len(response.json) == 1
    assert response.json[0]["author"] == "Author A"


def test_sort_by_year(client):
    client.post("/books", json=book_payload(title="New", year=2020))
    client.post("/books", json=book_payload(title="Old", year=1999))
    response = client.get("/books?sort_by=year")
    assert [book["year"] for book in response.json] == [1999, 2020]


def test_swagger_available(client):
    response = client.get("/apidocs/")
    assert response.status_code == 200
