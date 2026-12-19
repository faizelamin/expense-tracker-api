# Expense Tracker API

A REST API for tracking expenses, built with FastAPI and SQLite.

## Features

- Add, list, update and delete expenses
- Data saved in a SQLite database
- Interactive API docs at /docs

## Setup

    python -m venv venv
    .\venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    python -m uvicorn main:app —reload

Then open http://127.0.0.1:8000/docs

## Endpoints

| Method | Path | Description |
|———|——|-————|
| GET | /expenses | List all expenses |
| POST | /expenses | Add an expense |
| PUT | /expenses/{id} | Update an expense |
| DELETE | /expenses/{id} | Delete an expense 