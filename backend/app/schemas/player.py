from pydantic import BaseModel
from typing import List, Optional


class PlayerStatsSchema(BaseModel):
    career_points: int
    career_assists: int
    career_rebounds: int
    career_3pm: int
    career_blocks: int
    career_steals: int

    class Config:
        from_attributes = True


class PlayerSchema(BaseModel):
    id: int
    name: str
    positions: List[str]
    active: bool
    headshot_url: Optional[str] = None
    stats: PlayerStatsSchema

    class Config:
        from_attributes = True
