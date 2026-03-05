"""API route handlers: GET /pets, POST /inquiries."""

import asyncio
import random
import string
from datetime import datetime, timezone

from fastapi import APIRouter, Query
from fastapi.responses import JSONResponse

from app.models.inquiry import ErrorResponse, InquiryCreate, ValidationErrorResponse
from app.models.pet import Species, Size
from app.services.pets import filter_pets, get_pet_by_id

router = APIRouter()


# ---- GET /pets ----


@router.get(
    "/pets",
    response_model=None,
    responses={200: {"description": "List of pets (possibly empty)"}},
)
async def list_pets(
    species: Species | None = Query(None, description="Filter by species"),
    size: Size | None = Query(None, description="Filter by size"),
    available: bool | None = Query(None, description="Filter by availability"),
) -> JSONResponse:
    """
    List pets with optional filters. All filters are ANDed.
    Includes a short delay to simulate real-world latency.
    """
    delay_ms = random.randint(200, 400)
    await asyncio.sleep(delay_ms / 1000.0)
    pets = filter_pets(species=species, size=size, available=available)
    return JSONResponse(
        content={"data": [p.model_dump() for p in pets]},
        status_code=200,
    )


# ---- POST /inquiries ----


def _generate_inquiry_id() -> str:
    """Generate a short random inquiry id: inq_<6 chars>."""
    chars = string.ascii_lowercase + string.digits
    suffix = "".join(random.choices(chars, k=6))
    return f"inq_{suffix}"


def _validation_error_response(field_errors: dict[str, str]) -> JSONResponse:
    """Build 400 response with VALIDATION_ERROR and fieldErrors."""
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


@router.post(
    "/inquiries",
    response_model=None,
    responses={
        200: {"description": "Inquiry accepted"},
        400: {"description": "Validation error", "model": ValidationErrorResponse},
        404: {"description": "Pet not found", "model": ErrorResponse},
    },
)
async def create_inquiry(body: InquiryCreate) -> JSONResponse:
    """
    Submit an inquiry for a pet. Not persisted.
    Validates petId exists, fullName (min 2), email format, message (min 10).
    """
    pet = get_pet_by_id(body.petId)
    if pet is None:
        return JSONResponse(
            status_code=404,
            content={
                "ok": False,
                "error": {
                    "code": "NOT_FOUND",
                    "message": "Pet not found",
                },
            },
        )

    # Pydantic already validated; build success response
    inquiry_id = _generate_inquiry_id()
    received_at = datetime.now(timezone.utc).isoformat()
    return JSONResponse(
        status_code=200,
        content={
            "ok": True,
            "inquiryId": inquiry_id,
            "receivedAt": received_at,
            "petId": body.petId,
            "petName": pet.name,
            "imageUrl": pet.image_url,
        },
    )
