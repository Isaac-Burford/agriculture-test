"""FastAPI application entrypoint."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.api import router as api_router

app = FastAPI(
    title="Interview REST API",
    description="REST API for pets and inquiries (in-memory only).",
    version="0.1.0",
)

app.include_router(api_router, prefix="", tags=["api"])


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    _request: Request, exc: RequestValidationError
) -> JSONResponse:
    """Convert Pydantic validation errors to 400 with VALIDATION_ERROR and fieldErrors."""
    field_errors: dict[str, str] = {}
    for err in exc.errors():
        loc = err.get("loc", ())
        # loc is e.g. ("body", "fullName") or ("body", "email"); use last as field name
        if len(loc) >= 2 and loc[0] == "body":
            field = str(loc[1])
        elif loc:
            field = str(loc[-1])
        else:
            field = "unknown"
        msg = err.get("msg", "Invalid value")
        # Keep first error per field
        if field not in field_errors:
            field_errors[field] = msg
    return JSONResponse(
        status_code=400,
        content={
            "ok": False,
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Invalid input",
                "fieldErrors": field_errors,
            },
        },
    )
