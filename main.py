from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, Field, ValidationError
import csv
from sqlalchemy.orm import Session
from database import SessionLocal
from sqlalchemy import select
from models import Expense


# Create the FastAPI application
app = FastAPI(
    title="Expense Tracker API",
    description="A CRUD API for managing expenses",
    version="1.0.0"
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Expense Request Model (How client should sends the data)
class ExpenseCreate(BaseModel):
    title: str = Field(min_length=2, max_length=100)
    amount: float = Field(gt=0)
    category: str
    description: str | None = None

#Response Model- Defines how the api sends the response back(structure of the response, which fields, datatype of those fields etc should return as response)
class ExpenseResponse(BaseModel):
    id: int
    title: str
    amount: float
    category: str
    description: str | None = None


# Temporary in-memory storage
expenses = []

# Reading the expenses from the csv file, validating it using pydantic and appending it to the list
with open("sample_expense.csv", mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    try:
        for row_number, row in enumerate(reader, start=2):
            validated_expense = ExpenseCreate(
                title=row["Title"],
                amount=row["Amount"],
                category=row["Category"],
                description=row["Description"] or None
            )
            expense = {
                "id": int(row["ID"]),
                **validated_expense.model_dump()
            }
            expenses.append(expense)
    except ValidationError as error:
        print(f"Skipping invalid CSV row {row_number} : {error}")
    except (ValueError, KeyError) as error:
        print(f"Skipping CSV row {row_number}: {error}")
    

# Generate the next available expense ID
next_expense_id = max(
    (expense["id"] for expense in expenses),
    default=0
) + 1

# First API endpoint
@app.get("/")
async def home():
    return {
        "message": "Welcome to Expense Tracker API!",
        "status": "Running successfully"
    }

@app.post("/expenses", status_code=201, response_model=ExpenseResponse)
async def create_expense(
    expense: ExpenseCreate,
    db: Session = Depends(get_db)
):
    new_expense = Expense(
        title=expense.title,
        amount=expense.amount,
        category=expense.category,
        description=expense.description
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return new_expense

# Retrieve all the expenses
# @app.get("/expenses")
# async def get_expenses():
#     return expenses

# Retrieve the expense with the expense_id
@app.get("/expenses/{expense_id}", response_model=ExpenseResponse)
async def get_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):
    expense = db.get(Expense, expense_id)

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense Not Found"
        )

    return expense

# Retrieving the data with category filter as query parameter.
@app.get("/expenses", response_model=list[ExpenseResponse])
async def get_expenses(
    category: str | None = None,
    min_amount: float | None = None,
    db: Session = Depends(get_db)
):
    query = select(Expense)

    if category:
        query = query.where(Expense.category.ilike(category))

    if min_amount is not None:
        query = query.where(Expense.amount >= min_amount)

    expenses = db.scalars(query).all()

    return expenses


@app.put("/expenses/{expense_id}", response_model=ExpenseResponse)
async def update_expense(expense_id: int, updated_expense: ExpenseCreate):
    for index, expense in enumerate(expenses):
        if expense["id"] == expense_id:
            updated_record = {
                "id": expense_id,
                **updated_expense.model_dump()
            }

            expenses[index] = updated_record
            return updated_record

    raise HTTPException(
        status_code=404,
        detail="Expense Not Found"
    )

@app.delete("/expenses/{expense_id}")
async def delete_expense(expense_id: int):
    for index, expense in enumerate(expenses):
        if expense["id"] == expense_id:
            deleted_expense = expenses.pop(index)
            return{
                "message": "Expense deleted successfully",
                "deleted_expense" : deleted_expense
            }
    raise HTTPException(status_code= 404, detail= "Expense not found")
