"""FastAPI application: read-only bird endpoints."""

from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Path
from sqlalchemy import select
from sqlalchemy.orm import Session

from .database import Base, SessionLocal, engine, get_db
from .models import Bird
from .schemas import BirdDetail, BirdSummary
from .seed import seed_birds


@asynccontextmanager
async def lifespan(_app: FastAPI):
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        seed_birds(db)
    yield


app = FastAPI(title="Birds API", lifespan=lifespan)


@app.get("/api/birds", response_model=list[BirdSummary])
def list_birds(db: Session = Depends(get_db)) -> list[Bird]:
    return list(db.scalars(select(Bird).order_by(Bird.name)).all())


@app.get("/api/birds/{bird_id}", response_model=BirdDetail)
def get_bird(
    bird_id: Annotated[int, Path(gt=0, description="Bird ID")],
    db: Session = Depends(get_db),
) -> Bird:
    bird = db.get(Bird, bird_id)
    if bird is None:
        raise HTTPException(status_code=404, detail="Bird not found")
    return bird
