from pydantic import BaseModel
from fastapi import FastAPI
from fastapi import FastAPI, HTTPException, status, Header


app = FastAPI(title="Personal Expense Tracker API")
class Expense(BaseModel):
    title: str
    amount: float
    category: str

class ExpenseUpdate(BaseModel):
    title: str
    amount: float
    category: str

class ExpensePartialUpdate(BaseModel):
    title: str | None = None
    amount: float | None = None
    category: str | None = None

# Temporary storage
expenses = []
next_expense_id = 1

@app.get("/")
def home():
    return {"message": "Welcome to Personal Expense Tracker API"}

# GET - Retrieve all expenses
@app.get("/expenses")
def get_expenses():
    return expenses

# POST - Add a new expense

@app.post("/expenses", status_code=status.HTTP_201_CREATED)
def add_expense(expense: Expense):
    global next_expense_id

    new_expense = {
        "id": next_expense_id,
        **expense.model_dump()
    }

    expenses.append(new_expense)

    next_expense_id += 1

    return {
        "message": "Expense added successfully",
        "expense": new_expense
    }




@app.get("/expenses/{expense_id}")
def get_expense(expense_id: int):

    for expense in expenses:
        if expense["id"] == expense_id:
            return expense

    raise HTTPException(
        status_code=404,
        detail="Expense not found"
    )



@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)

            return {
                "message": "Expense deleted successfully"
            }

    return {"message": "Expense not found"}


@app.get("/filter-expenses")
def filter_expenses(category: str):
    filtered = []

    for expense in expenses:
        if expense["category"].lower() == category.lower():
            filtered.append(expense)

    return filtered


@app.get("/expenses/{expense_id}")
def get_expense(expense_id: int):

    for expense in expenses:
        if expense["id"] == expense_id:
            return expense

    return {"message": "Expense not found"}


@app.get("/search-expenses")
def search_expenses(
    category: str = None,
    min_amount: float = 0
):
    results = []

    for expense in expenses:
        if category and expense["category"].lower() != category.lower():
            continue

        if expense["amount"] < min_amount:
            continue

        results.append(expense)

    return results

@app.get("/client-info")
def client_info(client_name: str | None = Header(default=None)):
    return {
        "message": "Header received successfully",
        "client_name": client_name
    }

@app.put("/expenses/{expense_id}")
def update_expense(expense_id: int, updated_expense: ExpenseUpdate):

    for expense in expenses:
        if expense["id"] == expense_id:

            expense.update(updated_expense.model_dump())

            return {
                "message": "Expense updated successfully",
                "expense": expense
            }

    raise HTTPException(status_code=404, detail="Expense not found")

@app.patch("/expenses/{expense_id}")
def partial_update_expense(
    expense_id: int,
    updated_data: ExpensePartialUpdate
):
    for expense in expenses:
        if expense["id"] == expense_id:

            update_data = updated_data.model_dump(exclude_unset=True)

            expense.update(update_data)

            return {
                "message": "Expense partially updated successfully",
                "expense": expense
            }

    raise HTTPException(status_code=404, detail="Expense not found")