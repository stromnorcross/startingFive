from sqlalchemy import Column, Integer, String, Date
from app.database import Base


class DailyChallenge(Base):
    __tablename__ = "daily_challenges"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, unique=True, index=True, nullable=False)
    category = Column(String, nullable=False)
    target_number = Column(Integer, nullable=False)
    puzzle_number = Column(Integer, unique=True, nullable=False)
