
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
- Responsive layout for desktop and mobile screens
- Accessible navigation, form labels, keyboard focus indicators, and skip-to-content link


## Project Structure

- `app.py` — Flask routes and application logic
- `database.py` — SQLite database functions
- `schema.sql` — Database table definitions
- `seed.sql` — Sample blog content
- `templates/` — HTML templates
- `tests/` — Automated database and Flask tests
- `requirements.txt` — Python dependencies
- `static/css/style.css` — Stylesheet for the blog's layout, colors, forms, and responsive design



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


The project currently includes 13 automated tests: 5 database tests and 8 Flask integration and security tests.



## Security and Validation

Little Moments includes several security and validation measures:

- **CSRF protection:** Flask-WTF protects forms against cross-site request forgery.
- **Server-side validation:** Posts and comments cannot be submitted with empty titles or content.
- **Title length limits:** Post and comment titles are limited to 200 characters.
- **Tag validation:** Submitted tag IDs are checked against existing tags.
- **XSS protection:** Jinja2 automatically escapes content in standard HTML templates.
- **Error handling:** Requests for nonexistent blog posts return HTTP 404.
- **SQL injection protection:** Database queries use parameterized SQL statements with placeholders (`?`) instead of inserting user input directly into SQL commands.
- **Database integrity:** SQLite foreign keys are enabled, and database write operations use transactions with rollback handling when SQLite errors occur.


Automated tests check important validation rules and verify that form submissions without CSRF tokens are rejected.

### Current Limitations

- The application does not currently include user accounts or authentication. Post creation and editing are therefore not restricted to authorized users.
- The fallback Flask secret key is intended for local development only. A secure environment variable must be configured before deployment.
- The application is intended as a coursework prototype, not a production-ready public website.


## Setup Verification

The database initialization process was tested in a separate temporary folder.

Running `python database.py` successfully:

- Created a new SQLite database (`blog.db`)
- Created the required database tables using `schema.sql`
- Added sample blog content using `seed.sql`

This confirmed that the database can be initialized without an existing database file.

The project was also tested using pytest, with 13 automated tests passing.
