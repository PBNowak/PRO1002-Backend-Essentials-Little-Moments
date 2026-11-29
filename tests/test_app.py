
import database
from app import app


def test_homepage(tmp_path, monkeypatch):
    test_db = tmp_path / "test_blog.db"

    monkeypatch.setattr(database, "DATABASE", str(test_db))

    database.init_db()

    database.create_post(
        "My Test Blog Post",
        "A beautiful day in nature.",
        []
    )


    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200

    assert b"My Test Blog Post" in response.data

