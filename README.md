# Portfolio Analytics

A FastAPI-based API for portfolio analytics and calculations.

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at http://localhost:8000

## Docker

To run with Docker:

```bash
docker-compose up --build
```

## API Endpoints

- `GET /` - Welcome message