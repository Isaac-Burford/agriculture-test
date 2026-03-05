"""In-memory seed data for pets. No persistence."""

from app.models.pet import Pet

# Unsplash CDN direct image URLs (images.unsplash.com) with standard query params.
# Using distinct photo IDs for variety.
_IMG = "https://images.unsplash.com/photo-{}?auto=format&fit=crop&w=1200&q=80"

SEED_PETS: list[Pet] = [
    # Cats (3+)
    Pet(
        id="pet_001",
        name="Whiskers",
        species="cat",
        age_months=24,
        size="medium",
        price=120,
        image_url=_IMG.format("1645977179428-f9693166bfee"),
        available=True,
    ),
    Pet(
        id="pet_002",
        name="Luna",
        species="cat",
        age_months=8,
        size="small",
        price=180,
        image_url=_IMG.format("1574144611937-0df059b5ef3e"),
        available=True,
    ),
    Pet(
        id="pet_003",
        name="Shadow",
        species="cat",
        age_months=36,
        size="large",
        price=90,
        image_url=_IMG.format("1543852786-1cf6624b9987"),
        available=False,
    ),
    Pet(
        id="pet_004",
        name="Mittens",
        species="cat",
        age_months=14,
        size="small",
        price=150,
        image_url=_IMG.format("1561948955-570b270e7c36"),
        available=True,
    ),
    # Dogs (3+)
    Pet(
        id="pet_005",
        name="Buddy",
        species="dog",
        age_months=18,
        size="medium",
        price=200,
        image_url=_IMG.format("1587300003388-59208cc962cb"),
        available=True,
    ),
    Pet(
        id="pet_006",
        name="Tim",
        species="dog",
        age_months=48,
        size="large",
        price=140,
        image_url=_IMG.format("1503256207526-0d5d80fa2f47"),
        available=False,
    ),
    Pet(
        id="pet_007",
        name="Daisy",
        species="dog",
        age_months=6,
        size="small",
        price=220,
        image_url=_IMG.format("1518020382113-a7e8fc38eac9"),
        available=True,
    ),
    Pet(
        id="pet_008",
        name="Rocky",
        species="dog",
        age_months=30,
        size="large",
        price=160,
        image_url=_IMG.format("1596492784531-6e6eb5ea9993"),
        available=True,
    ),
    # Rabbits (2+)
    Pet(
        id="pet_009",
        name="Thumper",
        species="rabbit",
        age_months=12,
        size="small",
        price=75,
        image_url=_IMG.format("1585110396000-c9ffd4e4b308"),
        available=True,
    ),
    Pet(
        id="pet_010",
        name="Cotton",
        species="rabbit",
        age_months=20,
        size="medium",
        price=85,
        image_url=_IMG.format("1609151354448-c4a53450c6e9"),
        available=False,
    ),
    Pet(
        id="pet_011",
        name="Snowball",
        species="rabbit",
        age_months=5,
        size="small",
        price=95,
        image_url=_IMG.format("1535241749838-299277b6305f"),
        available=True,
    ),
    # Birds (2+)
    Pet(
        id="pet_012",
        name="Sky",
        species="bird",
        age_months=18,
        size="small",
        price=110,
        image_url=_IMG.format("1552728089-57bdde30beb3"),
        available=True,
    ),
    Pet(
        id="pet_013",
        name="Tweety",
        species="bird",
        age_months=9,
        size="small",
        price=130,
        image_url=_IMG.format("1606567595334-d39972c85dbe"),
        available=True,
    ),
    Pet(
        id="pet_014",
        name="Blue",
        species="bird",
        age_months=24,
        size="medium",
        price=100,
        image_url=_IMG.format("1452570053594-1b985d6ea890"),
        available=False,
    ),
]


def get_pets_store() -> list[Pet]:
    """Return the in-memory list of pets. Caller must not mutate."""
    return SEED_PETS
