"""
Enriches players in the database with NBA headshot URLs by matching names
against the nba_api static player list (no network call required).

Run after fetch_balldontlie.py:
    python -m app.seeds.enrich_headshots
"""
import sys

sys.path.insert(0, __file__.rsplit("/app/", 1)[0])

from app.database import SessionLocal
from app.models.player import Player

HEADSHOT_URL = "https://cdn.nba.com/headshots/nba/latest/260x190/{nba_id}.png"


def main():
    from nba_api.stats.static import players as static_players

    nba_list = static_players.get_players()
    # Build a lookup: lowercase full name → nba_id
    name_to_nba_id = {p["full_name"].strip().lower(): int(p["id"]) for p in nba_list}

    db = SessionLocal()
    players = db.query(Player).filter(Player.headshot_url.is_(None)).all()
    print(f"Enriching {len(players)} players without headshots...")

    matched = 0
    for player in players:
        nba_id = name_to_nba_id.get(player.name.strip().lower())
        if nba_id:
            player.nba_id = nba_id
            player.headshot_url = HEADSHOT_URL.format(nba_id=nba_id)
            matched += 1

    db.commit()
    db.close()
    print(f"Matched {matched}/{len(players)} players with NBA headshots.")


if __name__ == "__main__":
    main()
