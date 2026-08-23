# FastAPI Practice Project

This project contains a simple FastAPI application with examples of request models, form handling, query parameters, and route definitions.

## Features

- FastAPI app setup
- Pydantic models and validation
- Form login endpoint
- Product and offer creation examples
- Query parameter examples
- Event data handling with UUID, date, time, and timedelta

## Project structure

- `main.py` — API routes and Pydantic models
- `requirements.txt` — Python dependencies
- `.gitignore` — excludes virtual environment files and caches

## Setup

Create and activate the virtual environment:

```powershell
.\env\Scripts\Activate.ps1
```

If PowerShell blocks the script:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\env\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
uvicorn main:app --reload
```

Then open:

- http://127.0.0.1:8000
- http://127.0.0.1:8000/docs

## Example endpoints

- `GET /`
- `GET /movies`
- `POST /login`
- `POST /addproduct/{product_id}`
- `POST /adduser`
- `POST /addevent`
- `POST /addoffer`
- `POST /purchase`

## Notes

This is a learning/demo API intended for FastAPI practice and experimentation.