
import database
from app import app

import pytest


@pytest.fixture(autouse=True)
def configure_test_app():
    app.config["TESTING"] = True
    app.config["WTF_CSRF_ENABLED"] = False

    yield

    app.config["WTF_CSRF_ENABLED"] = True
    app.config["TESTING"] = False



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

def test_post_detail(tmp_path, monkeypatch):
    test_db = tmp_path / "test_blog.db"

    monkeypatch.setattr(database, "DATABASE", str(test_db))

    database.init_db()

    post_id = database.create_post(
        "A Walk in the Forest",
        "Today was a peaceful day in nature.",
        []
    )

    client = app.test_client()

    response = client.get(f"/post/{post_id}")

    assert response.status_code == 200
    assert b"A Walk in the Forest" in response.data
    assert b"Today was a peaceful day in nature." in response.data

def test_create_post_form(tmp_path, monkeypatch):
    test_db = tmp_path / "test_blog.db"

    monkeypatch.setattr(database, "DATABASE", str(test_db))
    database.init_db()

    client = app.test_client()

    response = client.post(
        "/post/new",
        data={
            "title": "My New Blog Post",
            "body": "A lovely afternoon outside."
        }
    )

    assert response.status_code == 302

    posts = database.get_all_posts()

    assert len(posts) == 1
    assert posts[0]["title"] == "My New Blog Post"

def test_create_post_empty_title(tmp_path, monkeypatch):
    test_db = tmp_path / "test_blog.db"

    monkeypatch.setattr(database, "DATABASE", str(test_db))
    database.init_db()

    client = app.test_client()

    response = client.post(
        "/post/new",
        data={
            "title": "",
            "body": "This post has no title."
        }
    )

    posts = database.get_all_posts()

    assert response.status_code == 400
    assert len(posts) == 0

def test_submit_comment(tmp_path, monkeypatch):
    test_db = tmp_path / "test_blog.db"

    monkeypatch.setattr(database, "DATABASE", str(test_db))
    database.init_db()

    post_id = database.create_post(
        "A Rainy Afternoon",
        "A quiet day at home.",
        []
    )

    client = app.test_client()

    response = client.post(
        f"/post/{post_id}/comment",
        data={
            "title": "Lovely Story",
            "body": "I really enjoyed reading this!"
        }
    )

    comments = database.get_comments_for_post(post_id)

    assert response.status_code == 302
    assert len(comments) == 1
    assert comments[0]["title"] == "Lovely Story"
    assert comments[0]["body"] == "I really enjoyed reading this!"

def test_create_post_long_title(tmp_path, monkeypatch):
    test_db = tmp_path / "test_blog.db"

    monkeypatch.setattr(database, "DATABASE", str(test_db))
    database.init_db()

    client = app.test_client()

    response = client.post(
        "/post/new",
        data={
            "title": "A" * 201,
            "body": "This post has a title that is too long."
        }
    )

    posts = database.get_all_posts()

    assert response.status_code == 400
    assert len(posts) == 0

def test_csrf_protection(tmp_path, monkeypatch):
    test_db = tmp_path / "test_blog.db"

    monkeypatch.setattr(database, "DATABASE", str(test_db))
    database.init_db()

    app.config["WTF_CSRF_ENABLED"] = True

    client = app.test_client()

    response = client.post(
        "/post/new",
        data={
            "title": "Unprotected Post",
            "body": "This request has no CSRF token."
        }
    )

    posts = database.get_all_posts()

    assert response.status_code == 400
    assert len(posts) == 0

def test_edit_post_form(tmp_path, monkeypatch):
    test_db = tmp_path / "test_blog.db"

    monkeypatch.setattr(database, "DATABASE", str(test_db))
    database.init_db()

    post_id = database.create_post(
        "Original Title",
        "Original content.",
        []
    )

    client = app.test_client()

    response = client.post(
        f"/post/{post_id}/edit",
        data={
            "title": "Updated Title",
            "body": "Updated content."
        }
    )

    post = database.get_post(post_id)

    assert response.status_code == 302
    assert post["title"] == "Updated Title"
    assert post["body"] == "Updated content."







