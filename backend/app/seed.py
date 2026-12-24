"""Idempotent seed of sample birds."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import Bird

SAMPLE_BIRDS = [
    {
        "name": "Common Kingfisher",
        "habitat": "Slow rivers, streams and lakes with clear water and earth banks for nesting.",
        "diet": "Small fish, plus aquatic insects and tadpoles.",
        "fun_fact": "It closes a protective third eyelid as it plunges into the water after prey.",
        "photo_url": "/birds/kingfisher.svg",
        "thumbnail_url": "/birds/kingfisher.svg",
    },
    {
        "name": "Barn Owl",
        "habitat": "Open farmland, grassland and marsh edges, nesting in barns and tree hollows.",
        "diet": "Mostly voles, mice and shrews.",
        "fun_fact": "Its heart-shaped face funnels sound to its ears, letting it hunt in near darkness.",
        "photo_url": "/birds/barn-owl.svg",
        "thumbnail_url": "/birds/barn-owl.svg",
    },
    {
        "name": "Greater Flamingo",
        "habitat": "Shallow salt lakes, lagoons and coastal mudflats.",
        "diet": "Brine shrimp, algae and small invertebrates filtered from the water.",
        "fun_fact": "Its pink colour comes from pigments in the food it eats.",
        "photo_url": "/birds/flamingo.svg",
        "thumbnail_url": "/birds/flamingo.svg",
    },
    {
        "name": "Kakapo",
        "habitat": "Predator-free forested islands of New Zealand.",
        "diet": "Leaves, seeds, fruit and pollen, especially rimu fruit.",
        "fun_fact": "It is the world's heaviest parrot and cannot fly.",
        "photo_url": None,
        "thumbnail_url": None,
    },
]


def seed_birds(db: Session) -> None:
    """Insert any sample birds that are not stored yet (matched by name)."""
    existing = set(db.scalars(select(Bird.name)).all())
    added = False
    for data in SAMPLE_BIRDS:
        if data["name"] not in existing:
            db.add(Bird(**data))
            added = True
    if added:
        db.commit()
