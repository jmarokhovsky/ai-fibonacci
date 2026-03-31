# ai-fibonacci

Simple Python API for Fibonacci generation with basic login.

## Features

- `POST /fibonacci`: logs in a user and generates a Fibonacci list
- `GET /fibonacci/history`: gets previously generated lists for that user
- `PUT /fibonacci`: no-op endpoint
- `PATCH /fibonacci`: no-op endpoint

## Quick start

1. Create and activate a virtual environment (optional but recommended).
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Start the API:
   - `uvicorn app:app --reload`

API docs are available at:
- `http://127.0.0.1:8000/docs`

## Demo login accounts

- `alice` / `password123`
- `bob` / `letmein`

## Request examples

Generate numbers:

```bash
curl -X POST "http://127.0.0.1:8000/fibonacci" \
  -H "Content-Type: application/json" \
  -d "{\"username\":\"alice\",\"password\":\"password123\",\"amount\":8}"
```

Get history:

```bash
curl "http://127.0.0.1:8000/fibonacci/history?username=alice&password=password123"
```
