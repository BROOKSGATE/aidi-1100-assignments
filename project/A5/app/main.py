# Assignment 2 - Question 1: Add Two Numbers
from fastapi import FastAPI

app = FastAPI()

# GET because we are only reading inputs and calculating, not saving anything
@app.get("/add")
def add(a: int, b: int):
    # a and b are typed as int, so FastAPI converts "2" -> 2 before we add
    return {"sum": a + b}

# --- Assignment 5: /predict, added below my A2 code (which is unchanged above) ---
import sqlite3
import sys
from datetime import date
from pathlib import Path

from fastapi import Request
from fastapi.exception_handlers import request_validation_exception_handler
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # project/A5
import predict  # noqa: E402  the Part 3 pipeline: address -> lot -> A4 features -> model


class PredictRequest(BaseModel):
    """What the caller sends. Pydantic checks it before /predict runs."""
    address: str = Field(min_length=1, examples=["172-27 Brocher Road, Queens, NY 11434"])
    proposed_sale_date: date = Field(examples=["2025-09-15"])

    @field_validator("proposed_sale_date", mode="before")
    @classmethod
    def only_iso_text(cls, value):
        # Only "YYYY-MM-DD" text: a number like 20250915 would otherwise be read as a timestamp
        if not isinstance(value, str) or len(value) != 10:
            raise ValueError("use YYYY-MM-DD")
        return value


def error(status, code, message, **extra):
    return JSONResponse(status_code=status, content={"detail": {"error": code, "message": message, **extra}})


@app.exception_handler(predict.PredictError)
async def pipeline_error(request: Request, e: predict.PredictError):
    # A request the pipeline can't answer: a status and a message the caller can act on
    return error(e.status, e.code, e.message, **e.extra)


@app.exception_handler(RequestValidationError)
async def bad_request(request: Request, e: RequestValidationError):
    if request.url.path != "/predict":
        return await request_validation_exception_handler(request, e)  # /add keeps A2's behaviour
    if any("proposed_sale_date" in err["loc"] for err in e.errors()):
        return error(422, "invalid_date", "proposed_sale_date must be a real date in YYYY-MM-DD format.")
    return error(422, "invalid_address", "Use '<house number> <street>, Queens, NY <5-digit ZIP>'.")


# POST because the request is a JSON body checked by Pydantic; it still changes nothing on the server
@app.post("/predict")
def predict_sale(body: PredictRequest):
    try:
        return predict.predict(body.address, body.proposed_sale_date.isoformat())
    except sqlite3.OperationalError:
        # The imported data isn't there: say how to fix it instead of crashing
        return error(503, "data_not_loaded", "Run the import and mount a5.sqlite, then try again.")


# --- Web app: a page at / that calls /predict and shows the answer (after A5 was submitted) ---
from fastapi.responses import FileResponse  # noqa: E402

PAGE = Path(__file__).resolve().parent / "static" / "index.html"


@app.get("/", include_in_schema=False)
def home():
    # One static page, no build step: it calls /predict from the browser, so the API stays the single source of answers
    return FileResponse(PAGE)
