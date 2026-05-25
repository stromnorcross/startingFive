from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import engine, Base
from app.models import player, challenge, submission  # noqa: ensure models are registered
from app.routers import players, challenges, submissions

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Starting 5 API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(players.router)
app.include_router(challenges.router)
app.include_router(submissions.router)


@app.get("/health")
def health():
    return {"status": "ok"}
