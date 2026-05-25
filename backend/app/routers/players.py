from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.player import Player, PlayerStats
from app.schemas.player import PlayerSchema

router = APIRouter(prefix="/api/players", tags=["players"])


@router.get("/search", response_model=List[PlayerSchema])
def search_players(
    q: str = Query(..., min_length=1),
    limit: int = Query(default=8, le=20),
    db: Session = Depends(get_db),
):
    query = q.strip()
    players = (
        db.query(Player)
        .join(Player.stats)
        .filter(Player.name.ilike(f"%{query}%"))
        .order_by(Player.name)
        .limit(limit)
        .all()
    )
    return players
