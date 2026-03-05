"""Pet domain model and types."""

from typing import Literal

from pydantic import BaseModel, Field

Species = Literal["cat", "dog", "rabbit", "bird"]
Size = Literal["small", "medium", "large"]


class Pet(BaseModel):
    """Pet entity as returned by the API."""

    id: str
    name: str
    species: Species
    age_months: int
    size: Size
    price: int
    image_url: str
    available: bool

    model_config = {"extra": "forbid"}
