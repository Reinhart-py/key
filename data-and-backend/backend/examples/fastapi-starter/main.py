"""Minimal production-ready FastAPI starter with RFC 9457 error handling and healthcheck."""

from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field


class AppError(Exception):
    def __init__(self, title: str, detail: str, status_code: int = 400, error_type: str = "about:blank"):
        self.title = title
        self.detail = detail
        self.status_code = status_code
        self.error_type = error_type


@asynccontextmanager
async def lifespan(_app: FastAPI):
    # Initialize DB pools / Redis clients on startup; close gracefully on shutdown.
    yield


app = FastAPI(title="Service API Starter", version="1.0.0", lifespan=lifespan)


@app.exception_handler(AppError)
async def problem_details_handler(request: Request, exc: AppError):
    return JSONResponse(
        status_code=exc.status_code,
        media_type="application/problem+json",
        content={
            "type": exc.error_type,
            "title": exc.title,
            "status": exc.status_code,
            "detail": exc.detail,
            "instance": str(request.url.path),
        },
    )


class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    price_cents: int = Field(ge=0)


@app.get("/healthz")
async def healthz():
    return {"status": "ok"}


@app.post("/v1/items", status_code=status.HTTP_201_CREATED)
async def create_item(payload: ItemCreate):
    return {"id": "item_demo_01", **payload.model_dump()}
