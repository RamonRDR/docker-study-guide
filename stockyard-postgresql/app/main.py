"""Stockyard 0.2.0: the same small inventory API, with FastAPI and PostgreSQL."""
from typing import Annotated

import psycopg
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

from app.database import connect

app = FastAPI(title="Stockyard", version="0.2.0")


class Item(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    sku: Annotated[str, Field(min_length=1, max_length=40, pattern=r"^[ -~]+$")]
    quantity: Annotated[int, Field(ge=0, le=1_000_000)]


@app.exception_handler(psycopg.OperationalError)
def database_unavailable(request: Request, error: psycopg.OperationalError):
    # The log says what failed; the client learns only that it can try again.
    print("database unavailable: " + type(error).__name__, flush=True)
    return JSONResponse({"error": "database unavailable"}, status_code=503)


@app.get("/health")
def health():
    with connect() as connection:
        connection.execute("SELECT 1 FROM items LIMIT 1")
    return {"status": "ok"}


@app.get("/items")
def list_items() -> list[Item]:
    with connect() as connection:
        rows = connection.execute("SELECT sku, quantity FROM items ORDER BY sku").fetchall()
    return [Item(sku=sku, quantity=quantity) for sku, quantity in rows]


@app.post("/items", status_code=201)
def store_item(item: Item) -> Item:
    with connect() as connection:
        connection.execute("INSERT INTO items VALUES (%s, %s) "
                           "ON CONFLICT (sku) DO UPDATE SET quantity = excluded.quantity",
                           (item.sku, item.quantity))
    return item
