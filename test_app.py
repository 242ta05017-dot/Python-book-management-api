
import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    """Create a test client with a temporary database."""
    database = tmp_path / "test_books.db"

    app = create_app(str(database))
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_get_all_books(client):
    """Test GET /books."""
    response = client.get("/books")
    assert response.status_code == 200
    assert response.json == []


def test_add_book(client):
    """Test POST /books."""
    response = client.post("/books", json={
        "title": "Python Basics",
        "author": "John Smith",
        "year": 2024
    })

    assert response.status_code == 201
    assert response.json["book"]["title"] == "Python Basics"


def test_get_single_book(client):
    """Test GET /books/<id>."""
    response = client.post("/books", json={
        "title": "Python Basics",
        "author": "John Smith",
        "year": 2024
    })

    book_id = response.json["book"]["id"]

    result = client.get(f"/books/{book_id}")

    assert result.status_code == 200
    assert result.json["title"] == "Python Basics"


def test_update_book(client):
    """Test PUT /books/<id>."""
    response = client.post("/books", json={
        "title": "Old Title",
        "author": "John",
        "year": 2020
    })

    book_id = response.json["book"]["id"]

    result = client.put(f"/books/{book_id}", json={
        "title": "New Title",
        "author": "John",
        "year": 2025
    })

    assert result.status_code == 200
    assert result.json["book"]["title"] == "New Title"


def test_delete_book(client):
    """Test DELETE /books/<id>."""
    response = client.post("/books", json={
        "title": "Delete Me",
        "author": "John",
        "year": 2020
    })

    book_id = response.json["book"]["id"]

    result = client.delete(f"/books/{book_id}")

    assert result.status_code == 200
    assert client.get(f"/books/{book_id}").status_code == 404


def test_missing_book(client):
    """Test that missing books return 404."""
    response = client.get("/books/999")
    assert response.status_code == 404


def test_missing_title(client):
    """Test that missing title returns 400."""
    response = client.post("/books", json={
        "author": "John",
        "year": 2024
    })

    assert response.status_code == 400


def test_invalid_year(client):
    """Test that invalid year returns 400."""
    response = client.post("/books", json={
        "title": "Python",
        "author": "John",
        "year": "twenty"
    })

    assert response.status_code == 400


def test_invalid_json(client):
    """Test that malformed JSON returns 400."""
    response = client.post(
        "/books",
        data="{invalid json",
        content_type="application/json"
    )

    assert response.status_code == 400


def test_missing_author(client):
    """Test that missing author returns 400."""
    response = client.post("/books", json={
        "title": "Python",
        "year": 2024
    })

    assert response.status_code == 400


def test_database_persistence(tmp_path):
    """Test that books remain after creating a new app."""
    database = str(tmp_path / "persistent.db")

    app1 = create_app(database)
    client1 = app1.test_client()

    response = client1.post("/books", json={
        "title": "Stored Book",
        "author": "Alice",
        "year": 2025
    })

    book_id = response.json["book"]["id"]

    # Create a new app using the same database.
    app2 = create_app(database)
    client2 = app2.test_client()

    result = client2.get(f"/books/{book_id}")

    assert result.status_code == 200
    assert result.json["title"] == "Stored Book"
