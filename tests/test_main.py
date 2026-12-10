
import pytest

import app.main as main
from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_notes():
    from app.database import get_connection

    connection = get_connection()
    connection.execute("DELETE FROM notes")
    connection.execute(
        "DELETE FROM sqlite_sequence WHERE name = 'notes'"
    )
    connection.commit()
    connection.close()

# Test 1: Root endpoint
def test_root():
    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "Welcome to SecureNotes API",
        "status": "running"
    }


# Test 2: Create a note
def test_create_note():
    response = client.post(
        "/notes",
        json={
            "title": "My First Test Note",
            "content": "Testing note creation with Pytest."
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "My First Test Note"
    assert data["content"] == "Testing note creation with Pytest."
    assert "id" in data


# Test 3: Get all notes
def test_get_notes():
    response = client.get("/notes")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# Test 4: Get a specific note
def test_get_note():
    create_response = client.post(
        "/notes",
        json={
            "title": "Specific Note",
            "content": "Testing retrieval by ID."
        }
    )

    note_id = create_response.json()["id"]

    response = client.get(f"/notes/{note_id}")

    assert response.status_code == 200
    assert response.json()["id"] == note_id
    assert response.json()["title"] == "Specific Note"


# Test 5: Update a note
def test_update_note():
    create_response = client.post(
        "/notes",
        json={
            "title": "Old Title",
            "content": "Old content."
        }
    )

    note_id = create_response.json()["id"]

    response = client.put(
        f"/notes/{note_id}",
        json={
            "title": "Updated Title",
            "content": "Updated content."
        }
    )

    assert response.status_code == 200
    assert response.json()["id"] == note_id
    assert response.json()["title"] == "Updated Title"
    assert response.json()["content"] == "Updated content."


# Test 6: Delete a note
def test_delete_note():
    create_response = client.post(
        "/notes",
        json={
            "title": "Note to Delete",
            "content": "This note should be deleted."
        }
    )

    note_id = create_response.json()["id"]

    response = client.delete(f"/notes/{note_id}")

    assert response.status_code == 200
    assert response.json()["message"] == "Note deleted successfully"

    get_response = client.get(f"/notes/{note_id}")

    assert get_response.status_code == 404

# Test 7: Request a note that does not exist
def test_get_nonexistent_note():
    response = client.get("/notes/999")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Note not found"
    }

# Test 8: Update a note that does not exist
def test_update_nonexistent_note():
    response = client.put(
        "/notes/999",
        json={
            "title": "Updated Title",
            "content": "This note does not exist."
        }
    )

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Note not found"
    }

# Test 9: Reject a note with an empty title
def test_create_note_with_empty_title():
    response = client.post(
        "/notes",
        json={
            "title": "",
            "content": "This note has no title."
        }
    )

    assert response.status_code == 422

# Test 10: Reject a note with empty content
def test_create_note_with_empty_content():
    response = client.post(
        "/notes",
        json={
            "title": "Missing Content",
            "content": ""
        }
    )

    assert response.status_code == 422