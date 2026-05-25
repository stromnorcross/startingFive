from sqlalchemy import Column, Integer, String, Boolean, JSON, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Player(Base):
    __tablename__ = "players"

    id = Column(Integer, primary_key=True, index=True)
    nba_id = Column(Integer, nullable=True, unique=True, index=True)
    name = Column(String, index=True, nullable=False)
    positions = Column(JSON, default=list)
    active = Column(Boolean, default=True)
    headshot_url = Column(String, nullable=True)

    stats = relationship("PlayerStats", back_populates="player", uselist=False, cascade="all, delete-orphan")


class PlayerStats(Base):
    __tablename__ = "player_stats"

    id = Column(Integer, primary_key=True, index=True)
    player_id = Column(Integer, ForeignKey("players.id"), unique=True, nullable=False)
    career_points = Column(Integer, default=0)
    career_assists = Column(Integer, default=0)
    career_rebounds = Column(Integer, default=0)
    career_3pm = Column(Integer, default=0)
    career_blocks = Column(Integer, default=0)
    career_steals = Column(Integer, default=0)

    player = relationship("Player", back_populates="stats")
