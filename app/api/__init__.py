"""API package."""

from fastapi import APIRouter

from app.api import routes

router = APIRouter()
router.include_router(routes.router, prefix="", tags=["default"])
