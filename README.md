# Bookstore API

A simple and clean REST API built using **FastAPI** and **PostgreSQL** to manage books in a bookstore.

---

## Objective

This API allows you to:

- Add new books   
- View all books   
- View details of a single book  
- Update existing book information  
- Delete books   

Each book contains:
- `id`: Auto-incremented ID
- `title`: Book title (string)
- `author`: Author's name (string)
- `price`: Book price (float, must be positive)
- `in_stock`: Availability status (boolean)

---

## Technologies Used

- **Python**
- **FastAPI** for building the API
- **SQLAlchemy** as ORM
- **PostgreSQL** for the database
- **Pydantic** for validation
- **Uvicorn** as ASGI server
- **dotenv** to load environment variables

---

## 1. Setup Instructions


git clone https://github.com/your-username/bookstore-api.git
cd bookstore-api


## 2. Create a virtual environment


python -m venv venv
source venv/bin/activate


## 3. Install dependencies


pip install -r requirements.txt


## 4. Set up .env file


Create a .env file in the root directory with:
DATABASE_URL=postgresql://<username>:<password>@localhost:5432/<database_name> # CHANGE IT TO YOURS.

Make sure PostgreSQL is running and the database bookstore exists


## How to Run the API
You can start the FastAPI server in development mode using:

uvicorn main:app --reload

You’ll see logs like:

Uvicorn running on http://127.0.0.1:8000

Then open your browser to access the documentation:

Swagger UI (Interactive docs): http://127.0.0.1:8000/docs

## OR 

Run the run.bat file

## How to Test the API

Use Swagger UI or Postman to test the following endpoints:

## Add a book
POST /books
Provide title, author, price, and in_stock in the JSON body.

## View all books
GET /books
Returns a list of all books in the database.

## Fetch a single book by ID
GET /books/{id}
Replace {id} with the book’s actual ID.

## Update book details
PUT /books/{id}
Modify title, author, price, or in_stock by ID.

## Delete a book
DELETE /books/{id}
Permanently remove a book from the database by ID.
