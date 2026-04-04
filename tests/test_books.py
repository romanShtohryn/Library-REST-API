from fastapi.testclient import TestClient
from main import app
from uuid import uuid4

client = TestClient(app)

def test_add_and_get_book():
    response = client.post("/books/", json={
        "title": "Test Book",
        "author": "Tester",
        "description": "Just a test",
        "status": "available",
        "year": 2024
    })
    assert response.status_code == 201
    book = response.json()
    book_id = book["id"]

    get_response = client.get(f"/books/{book_id}")
    assert get_response.status_code == 200
    assert get_response.json()["title"] == "Test Book"

def test_delete_book_idempotent():
    book_id = uuid4()
    response = client.delete(f"/books/{book_id}")
    assert response.status_code == 204
    response2 = client.delete(f"/books/{book_id}")
    assert response2.status_code == 204