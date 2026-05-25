"""
Run with:  python -m app.seeds.seed
from the backend/ directory.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from app.database import engine, SessionLocal, Base
from app.models.player import Player, PlayerStats
from app.models.challenge import DailyChallenge
from app.models.submission import Submission
from app.seeds.players_data import PLAYERS
from app.seeds.challenges_data import get_challenges_with_dates


def seed():
    print("Creating tables...")
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        if db.query(Player).count() > 0:
            print("Players already seeded. Skipping player seed.")
        else:
            print(f"Seeding {len(PLAYERS)} players...")
            for data in PLAYERS:
                player = Player(
                    name=data["name"],
                    positions=data["positions"],
                    active=data["active"],
                )
                db.add(player)
                db.flush()

                stats = PlayerStats(
                    player_id=player.id,
                    **data["stats"],
                )
                db.add(stats)

            db.commit()
            print(f"✓ {len(PLAYERS)} players seeded.")

        challenges = get_challenges_with_dates()
        seeded_count = 0
        for c in challenges:
            existing = db.query(DailyChallenge).filter(DailyChallenge.date == c["date"]).first()
            if not existing:
                challenge = DailyChallenge(**c)
                db.add(challenge)
                seeded_count += 1

        db.commit()
        print(f"✓ {seeded_count} new challenges seeded ({len(challenges)} total).")

    finally:
        db.close()


if __name__ == "__main__":
    seed()
