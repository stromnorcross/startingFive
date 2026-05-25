from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.player import Player
from app.models.challenge import DailyChallenge
from app.models.submission import Submission
from app.schemas.submission import SubmissionRequest, SubmissionResult
from app.schemas.challenge import CATEGORY_DISPLAY

router = APIRouter(prefix="/api/submissions", tags=["submissions"])

SCORE_LABELS = [
    (0, "PERFECT"),
    (0.1, "ELITE"),
    (0.5, "GREAT"),
    (2.0, "GOOD"),
    (5.0, "DECENT"),
    (10.0, "CLOSE"),
    (float("inf"), "MISS"),
]


def _score_label(difference: int, target: int) -> str:
    pct = (difference / target) * 100 if target else 0
    for threshold, label in SCORE_LABELS:
        if pct <= threshold:
            return label
    return "MISS"


@router.post("", response_model=SubmissionResult)
def submit_lineup(payload: SubmissionRequest, db: Session = Depends(get_db)):
    if len(payload.player_ids) != 5:
        raise HTTPException(status_code=400, detail="Exactly 5 players required.")
    if len(set(payload.player_ids)) != 5:
        raise HTTPException(status_code=400, detail="Players must be unique.")

    challenge = db.query(DailyChallenge).filter(DailyChallenge.id == payload.challenge_id).first()
    if not challenge:
        raise HTTPException(status_code=404, detail="Challenge not found.")

    players = db.query(Player).filter(Player.id.in_(payload.player_ids)).all()
    if len(players) != 5:
        raise HTTPException(status_code=404, detail="One or more players not found.")

    category = challenge.category
    total = sum(getattr(p.stats, category, 0) for p in players)
    difference = abs(total - challenge.target_number)
    is_over = total > challenge.target_number
    pct_off = (difference / challenge.target_number * 100) if challenge.target_number else 0

    db_submission = Submission(
        challenge_id=challenge.id,
        player_ids=payload.player_ids,
        total=total,
        difference=difference,
        is_over=is_over,
    )
    db.add(db_submission)
    db.commit()

    ordered = {p.id: p for p in players}
    ordered_players = [ordered[pid] for pid in payload.player_ids]

    return SubmissionResult(
        total=total,
        difference=difference,
        is_over=is_over,
        percentage_off=round(pct_off, 2),
        score_label=_score_label(difference, challenge.target_number),
        players=ordered_players,
    )
