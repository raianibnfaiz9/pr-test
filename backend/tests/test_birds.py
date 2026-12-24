import os
import tempfile

# Point the app at a throwaway database before it is imported.
_tmp_dir = tempfile.mkdtemp()
os.environ["DATABASE_URL"] = "sqlite:///" + os.path.join(_tmp_dir, "test_birds.db").replace("\\", "/")

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import func, select  # noqa: E402

from app.database import SessionLocal  # noqa: E402
from app.main import app  # noqa: E402
from app.models import Bird  # noqa: E402
from app.seed import seed_birds  # noqa: E402


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c


def test_list_birds_returns_grid_fields(client):
    response = client.get("/api/birds")
    assert response.status_code == 200
    birds = response.json()
    names = [b["name"] for b in birds]
    assert "Common Kingfisher" in names
    for bird in birds:
        assert set(bird.keys()) == {"id", "name", "thumbnail_url"}


def test_get_bird_returns_detail_fields(client):
    birds = client.get("/api/birds").json()
    kingfisher = next(b for b in birds if b["name"] == "Common Kingfisher")
    response = client.get(f"/api/birds/{kingfisher['id']}")
    assert response.status_code == 200
    detail = response.json()
    assert detail["name"] == "Common Kingfisher"
    assert detail["photo_url"] == "/birds/kingfisher.svg"
    for field in ("habitat", "diet", "fun_fact"):
        assert isinstance(detail[field], str) and detail[field]


def test_bird_without_photo_returns_null_photo_url(client):
    birds = client.get("/api/birds").json()
    kakapo = next(b for b in birds if b["name"] == "Kakapo")
    detail = client.get(f"/api/birds/{kakapo['id']}").json()
    assert detail["photo_url"] is None


def test_unknown_bird_returns_404(client):
    response = client.get("/api/birds/999999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Bird not found"}


@pytest.mark.parametrize("bad_id", ["abc", "0", "-3"])
def test_invalid_bird_id_returns_422(client, bad_id):
    response = client.get(f"/api/birds/{bad_id}")
    assert response.status_code == 422


def test_seed_is_idempotent(client):
    with SessionLocal() as db:
        before = db.scalar(select(func.count()).select_from(Bird))
        seed_birds(db)
        after = db.scalar(select(func.count()).select_from(Bird))
    assert before == after
