from pydantic import BaseModel
from typing import List
from app.schemas.player import PlayerSchema


class SubmissionRequest(BaseModel):
    challenge_id: int
    player_ids: List[int]


class SubmissionResult(BaseModel):
    total: int
    difference: int
    is_over: bool
    percentage_off: float
    score_label: str
    players: List[PlayerSchema]
