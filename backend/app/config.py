"""Application configuration read from environment variables."""

import os
from pathlib import Path

from dotenv import load_dotenv

# Load the repository-root .env if present; real environment variables win.
load_dotenv(Path(__file__).resolve().parents[2] / ".env", override=False)

# SQLAlchemy database URL (see .env.example).
DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./birds.db")
