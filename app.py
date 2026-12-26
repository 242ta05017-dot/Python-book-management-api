
import sqlite3
from flask import Flask, request, jsonify


def create_app(database="books.db"):
    """Create and configure the Flask book management API."""

    app = Flask(__name__)
    app.config["DATABASE"] = database

    def get_db():
        """Connect to the SQLite database."""
        return sqlite3.connect(app.config["DATABASE"])

    def initialize_database():
        """Create the books table if it does not exist."""
        with get_db() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    year INTEGER NOT NULL
                )
            """)

    initialize_database()

    def validate_book(data):
        """Validate book input and return cleaned book details."""
        if not isinstance(data, dict):
            return None, "Request body must be a JSON object."

        title = data.get("title")
        author = data.get("author")
        year = data.get("year")

        if not isinstance(title, str) or not title.strip():
            return None, "Title is required."

        if not isinstance(author, str) or not author.strip():
            return None, "Author is required."

        if isinstance(year, bool) or not isinstance(year, int):
            return None, "Year must be a number (integer)."

        return {
            "title": title.strip(),
            "author": author.strip(),
            "year": year
        }, None

    def get_book(book_id):
        """Find a book by its ID."""
        with get_db() as conn:
            conn.row_factory = sqlite3.Row
            book = conn.execute(
                "SELECT * FROM books WHERE id = ?",
                (book_id,)
            ).fetchone()

            return dict(book) if book else None

    @app.route("/books", methods=["GET"])
    def get_books():
        """Return all books."""
        with get_db() as conn:
            conn.row_factory = sqlite3.Row
            books = conn.execute(
                "SELECT * FROM books ORDER BY id"
            ).fetchall()

        return jsonify([dict(book) for book in books]), 200

    @app.route("/books/<int:book_id>", methods=["GET"])
    def get_single_book(book_id):
        """Return one book by ID."""
        book = get_book(book_id)

        if book is None:
            return jsonify({"error": "Book not found."}), 404

        return jsonify(book), 200

    @app.route("/books", methods=["POST"])
    def add_book():
        """Create a new book."""
        data = request.get_json(silent=True)
        book, error = validate_book(data)

        if error:
            return jsonify({"error": error}), 400

        with get_db() as conn:
            cursor = conn.execute(
                "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
                (book["title"], book["author"], book["year"])
            )
            book_id = cursor.lastrowid

        return jsonify({
            "message": "Book created successfully.",
            "book": get_book(book_id)
        }), 201

    @app.route("/books/<int:book_id>", methods=["PUT"])
    def update_book(book_id):
        """Update an existing book."""
        if get_book(book_id) is None:
            return jsonify({"error": "Book not found."}), 404

        data = request.get_json(silent=True)
        book, error = validate_book(data)

        if error:
            return jsonify({"error": error}), 400

        with get_db() as conn:
            conn.execute(
                """UPDATE books
                   SET title = ?, author = ?, year = ?
                   WHERE id = ?""",
                (book["title"], book["author"], book["year"], book_id)
            )

        return jsonify({
            "message": "Book updated successfully.",
            "book": get_book(book_id)
        }), 200

    @app.route("/books/<int:book_id>", methods=["DELETE"])
    def delete_book(book_id):
        """Delete a book by ID."""
        with get_db() as conn:
            cursor = conn.execute(
                "DELETE FROM books WHERE id = ?",
                (book_id,)
            )

        if cursor.rowcount == 0:
            return jsonify({"error": "Book not found."}), 404

        return jsonify({
            "message": "Book deleted successfully."
        }), 200

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
