import os
import sqlite3
from contextlib import closing 
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from models import Expense
app = FastAPI()

def connect():
    conn = sqlite3.connect(os.getenv("EXPENSES_DB", "expenses.db"))
    conn.row_factory = sqlite3.Row
    return conn

with closing (connect())as conn, conn:
    conn.execute("""CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        amount REAL NOT NULL)"""
    )

    @app.get("/")
    def home():
        return {"message": "Expense Tracker API"}
    @app.get("/expenses")
    def get_expenses():
        with closing(connect()) as conn:
            rows = conn.execute("SELECT * FROM expenses").fetchall()
            return [dict(row) for row in rows]
@app.post ("/expenses", status_code=201)
def add_expense (expense: Expense):
             with closing (connect()) as conn, conn:
              cur = conn.execute (
                 "INSERT INTO expenses (title, amount) VALUES (?, ?)",
                    (expense.title, expense.amount)
                    )
             return {"id": cur.lastrowid, "title": expense.title, "amount": expense.amount}
@app.put("/expenses/{expense_id}")
def update_expense(expense_id: int,expense: Expense):
     with closing (connect()) as conn,conn:
          cur =conn.execute(
               "UPDATE expenses SET title = ?, amount = ? WHERE id = ?",
               (expense.title, expense.amount, expense_id))
          if cur.rowcount == 0:
                raise HTTPException(status_code=404, detail="Expense not found")
          return {"id": expense_id, "title": expense.title, "amount": expense.amount}
@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id:int):
     with closing (connect()) as conn,conn:
          cur = conn.execute("DELETE FROM expenses WHERE  id = ?",(expense_id,))
     if cur.rowcount == 0:
          raise HTTPException(status_code =404,detail = "Expense not found")
     return {"deleted":expense_id}