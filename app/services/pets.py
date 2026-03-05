"""Pet lookup and filtering. In-memory only."""

from app.models.pet import Pet
from app.data.seed import get_pets_store


def get_pet_by_id(pet_id: str) -> Pet | None:
    """Return the pet with the given id, or None."""
    for pet in get_pets_store():
        if pet.id == pet_id:
            return pet
    return None


def filter_pets(
    *,
    species: str | None = None,
    size: str | None = None,
    available: bool | None = None,
) -> list[Pet]:
    """Return pets matching all given filters (AND logic)."""
    result = list(get_pets_store())
    if species is not None:
        result = [p for p in result if p.species == species]
    if size is not None:
        result = [p for p in result if p.size == size]
    if available is not None:
        result = [p for p in result if p.available == available]
    return result
