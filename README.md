
# Little Moments 🌿

Little Moments is a personal blogging application developed as part of the PRO1002 Backend Essentials course.

The blog focuses on nature, everyday life, and personal stories.

## Technologies Used

- Python
- Flask
- SQLite
- HTML and Jinja2 templates
- pytest for automated testing

## Features

- View blog posts on the homepage
- Read individual blog posts
- Create and edit posts
- Organize posts using tags
- Browse posts by tag
- Add comments to blog posts
- Validate form submissions
- Store posts, tags, and comments in SQLite

## Project Structure

- `app.py` — Flask routes and application logic
- `database.py` — SQLite database functions
- `schema.sql` — Database table definitions
- `seed.sql` — Sample blog content
- `templates/` — HTML templates
- `tests/` — Automated database and Flask tests
- `requirements.txt` — Python dependencies


## Installation and Setup

1. Clone the GitHub repository or download the project files.

2. Open the project folder in VS Code.

3. Create a Python virtual environment:

   ```powershell
   python -m venv .venv
   ```

4. Activate the virtual environment in PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

5. Install the required dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

6. Initialize the database and add sample blog posts:

   ```powershell
   python database.py
   ```

7. Start the Flask application:

   ```powershell
   python app.py
   ```

8. Open the following address in your browser:

   http://127.0.0.1:5000

The database is created locally using `schema.sql` and populated with example content from `seed.sql`.


## Automated Testing

Little Moments uses pytest for automated testing.

The tests are located in the `tests/` folder.

### Database Tests

`tests/test_database.py` includes five tests covering:

- Database table creation
- Creating and retrieving blog posts
- Updating existing posts
- Creating and retrieving comments
- Saving multiple tags for a blog post

### Flask Integration Tests

`tests/test_app.py` includes five tests covering:

- Displaying blog posts on the homepage
- Displaying individual blog posts
- Creating posts through the website
- Rejecting posts with empty titles
- Submitting comments through the website

All tests use temporary SQLite databases, so they do not modify the application's real blog data.

### Running the Tests

Run the following command from the main project folder:

```powershell
python -m pytest -v
```

The project currently includes 10 automated tests.
