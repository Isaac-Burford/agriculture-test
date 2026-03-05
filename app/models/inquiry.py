"""Inquiry request/response models."""

from pydantic import BaseModel, EmailStr, Field, field_validator


class InquiryCreate(BaseModel):
    """Request body for POST /inquiries."""

    petId: str
    fullName: str = Field(..., min_length=2)
    email: EmailStr
    message: str = Field(..., min_length=10)

    @field_validator("fullName")
    @classmethod
    def full_name_stripped(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("Full name is required")
        return v.strip()

    @field_validator("message")
    @classmethod
    def message_stripped(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("Message is required")
        return v.strip()


class InquiryResponse(BaseModel):
    """Success response for POST /inquiries."""

    ok: bool = True
    inquiryId: str
    receivedAt: str
    petId: str


class ErrorDetail(BaseModel):
    """Error payload for 4xx responses."""

    code: str
    message: str
    fieldErrors: dict[str, str] | None = None


class ErrorResponse(BaseModel):
    """Wrapper for error responses (404, etc.)."""

    ok: bool = False
    error: ErrorDetail


class ValidationErrorResponse(BaseModel):
    """Response for validation errors (400)."""

    ok: bool = False
    error: ErrorDetail
