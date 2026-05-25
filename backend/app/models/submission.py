from sqlalchemy import Column, Integer, JSON, Boolean, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.database import Base


class Submission(Base):
    __tablename__ = "submissions"

    id = Column(Integer, primary_key=True, index=True)
    challenge_id = Column(Integer, ForeignKey("daily_challenges.id"), nullable=False)
    player_ids = Column(JSON, nullable=False)
    total = Column(Integer, nullable=False)
    difference = Column(Integer, nullable=False)
    is_over = Column(Boolean, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
