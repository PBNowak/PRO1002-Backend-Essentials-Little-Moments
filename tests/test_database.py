
import database


def test_database_tables(tmp_path, monkeypatch):
    # Create a temporary database for testing
    test_db = tmp_path / "test_blog.db"

    monkeypatch.setattr(database, "DATABASE", str(test_db))

    # Create the database tables
    database.init_db()

    # Check that all four tables exist
    connection = database.get_connection()

    try:
        tables = connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
        """).fetchall()

        table_names = {table["name"] for table in tables}

        assert {"posts", "comments", "tags", "post_tags"}.issubset(
            table_names
        )

    finally:
        connection.close()

def test_create_post(tmp_path, monkeypatch):
    test_db = tmp_path / "test_blog.db"

    monkeypatch.setattr(database, "DATABASE", str(test_db))

    database.init_db()

    post_id = database.create_post(
        "Test Blog Post",
        "This is a test blog post.",
        []
    )

    post = database.get_post(post_id)

    assert post is not None
    assert post["title"] == "Test Blog Post"
    assert post["body"] == "This is a test blog post."

def test_update_post(tmp_path, monkeypatch):
    test_db = tmp_path / "test_blog.db"

    monkeypatch.setattr(database, "DATABASE", str(test_db))

    database.init_db()

    post_id = database.create_post(
        "Original Title",
        "Original content.",
        []
    )

    database.update_post(
        post_id,
        "Updated Title",
        "Updated content.",
        []
    )

    post = database.get_post(post_id)

    assert post["title"] == "Updated Title"
    assert post["body"] == "Updated content."

def test_create_comment(tmp_path, monkeypatch):
    test_db = tmp_path / "test_blog.db"

    monkeypatch.setattr(database, "DATABASE", str(test_db))

    database.init_db()

    # Create a post for the comment
    post_id = database.create_post(
        "Test Post",
        "This is a test post.",
        []
    )

    # Add a comment to the post
    database.create_comment(
        post_id,
        "Test Comment",
        "This is a test comment."
    )

    # Retrieve comments for the post
    comments = database.get_comments_for_post(post_id)

    assert len(comments) == 1
    assert comments[0]["title"] == "Test Comment"
    assert comments[0]["body"] == "This is a test comment."

def test_post_tags(tmp_path, monkeypatch):
    test_db = tmp_path / "test_blog.db"

    monkeypatch.setattr(database, "DATABASE", str(test_db))

    database.init_db()

    # Create two sample tags
    connection = database.get_connection()

    try:
        connection.execute(
            "INSERT INTO tags (name) VALUES (?)",
            ("Nature",)
        )
        connection.execute(
            "INSERT INTO tags (name) VALUES (?)",
            ("Everyday Life",)
        )
        connection.commit()

    finally:
        connection.close()

    # Create a post with both tags
    post_id = database.create_post(
        "A Walk in the Woods",
        "A peaceful afternoon in nature.",
        [1, 2]
    )

    # Retrieve the tags belonging to the post
    tags = database.get_tags_for_post(post_id)

    tag_names = {tag["name"] for tag in tags}

    assert tag_names == {"Nature", "Everyday Life"}
