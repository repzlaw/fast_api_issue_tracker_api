# FastAPI Issue Tracker API

A lightweight REST API for managing issues with FastAPI. Issue data is persisted locally in a JSON file, making the project easy to run without configuring a database.

## Features

- FastAPI-powered REST API
- Issue-related routes organized with `APIRouter`
- JSON file persistence
- Interactive Swagger UI documentation
- ReDoc API documentation
- Health-check endpoint
- CORS middleware enabled

## Project structure

```text
.
├── app/
│   ├── routes/
│   │   └── issues.py     # Issue API routes
│   ├── schemas.py        # Request and response models
│   └── storage.py        # JSON storage operations
├── data/
│   └── issues.json       # Persisted issue data
├── main.py               # FastAPI application entry point
├── requirements.txt      # Python dependencies
└── README.md
```

## Requirements

- Python 3.9 or later
- `pip`

## Setup

1. Clone the repository and enter the project directory.

2. Create a virtual environment:

   ```bash
   python3 -m venv .venv
   ```

3. Activate the virtual environment:

   macOS or Linux:

   ```bash
   source .venv/bin/activate
   ```

   Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

4. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Run the application

Start the development server with Uvicorn:

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

Opening the root URL redirects automatically to the interactive API documentation:

```text
http://127.0.0.1:8000/
```

## API documentation

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

Swagger UI lists the available issue endpoints, their request bodies, response schemas, and lets you send test requests directly from the browser.

## Health check

Check whether the service is running:

```bash
curl http://127.0.0.1:8000/health
```

Expected response:

```json
{
  "status": "ok"
}
```

## Data persistence

Issue records are stored in `data/issues.json`. Changes made through the API update this local file, so the data remains available after the server restarts.

This storage approach is suitable for development and small demonstrations. For concurrent or production workloads, replace it with a database and add authentication, validation, and automated tests as appropriate.
