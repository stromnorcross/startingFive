from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date

from app.database import get_db
from app.models.challenge import DailyChallenge
from app.schemas.challenge import DailyChallengeSchema

router = APIRouter(prefix="/api/challenges", tags=["challenges"])


@router.get("/today", response_model=DailyChallengeSchema)
def get_today_challenge(db: Session = Depends(get_db)):
    today = date.today()
    challenge = db.query(DailyChallenge).filter(DailyChallenge.date == today).first()
    if not challenge:
        # Fall back to the most recent available challenge
        challenge = (
            db.query(DailyChallenge)
            .filter(DailyChallenge.date <= today)
            .order_by(DailyChallenge.date.desc())
            .first()
        )
    if not challenge:
        raise HTTPException(status_code=404, detail="No challenge found. Run the seed script.")
    return DailyChallengeSchema.from_orm_with_display(challenge)


@router.get("/{challenge_date}", response_model=DailyChallengeSchema)
def get_challenge_by_date(challenge_date: date, db: Session = Depends(get_db)):
    challenge = db.query(DailyChallenge).filter(DailyChallenge.date == challenge_date).first()
    if not challenge:
        raise HTTPException(status_code=404, detail="Challenge not found for this date.")
    return DailyChallengeSchema.from_orm_with_display(challenge)
