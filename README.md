# Expense Tracker API

A RESTful API built with **FastAPI** and **PostgreSQL** to manage personal expenses. The project uses **SQLAlchemy 2.0** for database operations and **Pydantic** for request validation and response serialization.

## Tech Stack

- Python 3.12
- FastAPI
- PostgreSQL
- SQLAlchemy 2.0
- Pydantic
- Psycopg
- python-dotenv
- Uvicorn

## Features

- Retrieve all expenses.
- Retrieve an expense by its ID.
- Create new expenses.
- Filter expenses by category.
- Filter expenses by minimum amount.
- Validate request data using Pydantic.
- Store expense records in PostgreSQL.
- Manage database sessions using SQLAlchemy.

## Project Structure

```text
expense-tracker-api/
│
├── main.py
├── database.py
├── models.py
├── sample_expense.csv
├── requirements.txt
├── .gitignore
├── .env
└── .venv/
```

> `.env` and `.venv/` are excluded from Git using `.gitignore`.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd expense-tracker-api
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DB_USERNAME=your_database_username
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=expense_tracker_db
```

Replace the placeholder values with your local PostgreSQL credentials.

### 5. Start the application

```bash
uv
