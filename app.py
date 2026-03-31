from typing import Dict, List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Fibonacci API", version="1.0.0")

# Demo credentials for a basic login flow.
USERS: Dict[str, str] = {
    "alice": "password123",
    "bob": "letmein",
}

# Stores generated fibonacci lists for each user.
HISTORY: Dict[str, List[List[int]]] = {}


class FibonacciRequest(BaseModel):
    username: str = Field(min_length=1)
    password: str = Field(min_length=1)
    amount: int = Field(ge=1, le=1000)


class HistoryRequest(BaseModel):
    username: str = Field(min_length=1)
    password: str = Field(min_length=1)


def authenticate(username: str, password: str) -> None:
    if USERS.get(username) != password:
        raise HTTPException(status_code=401, detail="Invalid username or password.")


def fibonacci_numbers(amount: int) -> List[int]:
    if amount == 1:
        return [0]
    sequence = [0, 1]
    while len(sequence) < amount:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence


@app.post("/fibonacci")
def login_and_generate(request: FibonacciRequest) -> Dict[str, object]:
    authenticate(request.username, request.password)
    sequence = fibonacci_numbers(request.amount)
    HISTORY.setdefault(request.username, []).append(sequence)
    return {
        "message": "Login successful. Fibonacci list generated.",
        "amount_requested": request.amount,
        "sequence": sequence,
    }


@app.get("/fibonacci/history")
def get_history(username: str, password: str) -> Dict[str, object]:
    authenticate(username, password)
    return {
        "message": "History retrieved successfully.",
        "history": HISTORY.get(username, []),
    }


@app.put("/fibonacci")
def put_noop() -> Dict[str, str]:
    return {"message": "PUT is currently not implemented."}


@app.patch("/fibonacci")
def patch_noop() -> Dict[str, str]:
    return {"message": "PATCH is currently not implemented."}
