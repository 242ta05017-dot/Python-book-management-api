
# Book Management REST API

## Description

A simple REST API built using Python Flask and SQLite.
It supports creating, reading, updating and deleting books.

## Technologies Used

- Python
- Flask
- SQLite
- Pytest
- Requests

## Features

- Add books
- View all books
- View individual books
- Update book information
- Delete books
- Validate user input
- Handle invalid JSON
- Return proper HTTP status codes
- Store data permanently using SQLite

## Installation

Install dependencies:

pip install -r requirements.txt

## Run the Server

python app.py

The server runs at:

http://127.0.0.1:5000

## API Endpoints

### 1. GET /books

Description: Get all books.

Example request:

GET /books

Example response:

[
    {
        "id": 1,
        "title": "Python Basics",
        "author": "John Smith",
        "year": 2024
    }
]

Status: 200 OK

### 2. GET /books/<id>

Description: Get one book by ID.

Example request:

GET /books/1

Example response:

{
    "id": 1,
    "title": "Python Basics",
    "author": "John Smith",
    "year": 2024
}

Status: 200 OK

### 3. POST /books

Description: Create a new book.

Example request:

POST /books

JSON body:

{
    "title": "Python Basics",
    "author": "John Smith",
    "year": 2024
}

Example response:

{
    "message": "Book created successfully.",
    "book": {
        "id": 1,
        "title": "Python Basics",
        "author": "John Smith",
        "year": 2024
    }
}

Status: 201 Created

### 4. PUT /books/<id>

Description: Update an existing book.

Example request:

PUT /books/1

JSON body:

{
    "title": "Advanced Python",
    "author": "John Smith",
    "year": 2025
}

Example response:

{
    "message": "Book updated successfully.",
    "book": {
        "id": 1,
        "title": "Advanced Python",
        "author": "John Smith",
        "year": 2025
    }
}

Status: 200 OK

### 5. DELETE /books/<id>

Description: Delete a book.

Example request:

DELETE /books/1

Example response:

{
    "message": "Book deleted successfully."
}

Status: 200 OK

## Error Handling

- 400: Invalid input or malformed JSON.
- 404: Book not found.

## Run Tests

python -m pytest -v

## Database

SQLite stores book records in books.db.
The database remains available after the server restarts.

## Project Files

- app.py
- test_app.py
- books.db
- requirements.txt
- README.md
