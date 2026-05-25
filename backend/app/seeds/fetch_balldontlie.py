"""
Fetches real NBA player data using the BallDontLie API (https://www.balldontlie.io).

BallDontLie now requires a free API key. Get one at:
    https://www.balldontlie.io (takes ~30 seconds, no credit card)

Run from the backend/ directory:
    BDL_API_KEY=your_key python -m app.seeds.fetch_balldontlie

Or set BDL_API_KEY in your .env file and run:
    python -m app.seeds.fetch_balldontlie

Options:
    --min-pts N   Min career points to keep retired players (default: 3000)
    --limit N     Only process first N players (for testing)

After this, run enrich_headshots to add NBA CDN headshot URLs:
    python -m app.seeds.enrich_headshots
"""
import os
import sys
import time
import math
import argparse
import requests

sys.path.insert(0, __file__.rsplit("/app/", 1)[0])

from app.database import engine, SessionLocal, Base
from app.models.player import Player, PlayerStats

BASE_URL = "https://api.balldontlie.io/v1"
PAGE_SIZE = 100


def get_api_key() -> str:
    key = os.environ.get("BDL_API_KEY", "")
    if not key:
        # Try loading from .env
        env_path = os.path.join(os.path.dirname(__file__), "..", "..", ".env")
        if os.path.exists(env_path):
            for line in open(env_path):
                if line.startswith("BDL_API_KEY="):
                    key = line.split("=", 1)[1].strip()
    if not key:
        print("ERROR: BDL_API_KEY not set.")
        print("Get a free key at https://www.balldontlie.io then run:")
        print("  BDL_API_KEY=your_key python -m app.seeds.fetch_balldontlie")
        sys.exit(1)
    return key


def bdl_get(path: str, api_key: str, params: dict = None) -> dict:
    url = f"{BASE_URL}{path}"
    headers = {"Authorization": api_key}
    for attempt in range(4):
        try:
            r = requests.get(url, params=params, headers=headers, timeout=15)
            if r.status_code == 429:
                wait = 15 * (attempt + 1)
                print(f"\n  rate limited, waiting {wait}s...")
                time.sleep(wait)
                continue
            r.raise_for_status()
            return r.json()
        except requests.RequestException as e:
            if attempt == 3:
                raise
            time.sleep(3)
    return {}


def fetch_all_players(api_key: str) -> list[dict]:
    players = []
    cursor = None
    page_num = 0
    print("Fetching player list from BallDontLie...")
    while True:
        params = {"per_page": PAGE_SIZE}
        if cursor:
            params["cursor"] = cursor
        data = bdl_get("/players", api_key, params)
        batch = data.get("data", [])
        players.extend(batch)
        page_num += 1
        meta = data.get("meta", {})
        next_cursor = meta.get("next_cursor")
        print(f"  page {page_num} — {len(players)} players", end="\r")
        if not next_cursor or not batch:
            break
        cursor = next_cursor
        time.sleep(0.5)
    print(f"\nFetched {len(players)} players.")
    return players


def fetch_season_stats(player_id: int, api_key: str) -> list[dict]:
    """Return all game stats entries for a player (used to compute career totals)."""
    all_stats = []
    cursor = None
    while True:
        params = {"player_ids[]": player_id, "per_page": PAGE_SIZE}
        if cursor:
            params["cursor"] = cursor
        try:
            time.sleep(0.5)
            data = bdl_get("/stats", api_key, params)
        except Exception as e:
            print(f"\n    error: {e}")
            return all_stats
        batch = data.get("data", [])
        all_stats.extend(batch)
        next_cursor = data.get("meta", {}).get("next_cursor")
        if not next_cursor or not batch:
            break
        cursor = next_cursor
    return all_stats


def compute_career_totals(game_stats: list[dict]) -> dict:
    def s(key):
        return sum(int(g.get(key) or 0) for g in game_stats)
    return {
        "career_points": s("pts"),
        "career_assists": s("ast"),
        "career_rebounds": s("reb"),
        "career_3pm": s("fg3m"),
        "career_blocks": s("blk"),
        "career_steals": s("stl"),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-pts", type=int, default=3000)
    parser.add_argument("--limit", type=int, default=None)
    args = parser.parse_args()

    api_key = get_api_key()
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    all_players = fetch_all_players(api_key)
    if args.limit:
        all_players = all_players[: args.limit]

    total = len(all_players)
    saved = updated = skipped_low = skipped_existing = errors = 0

    print(f"\nFetching career totals for {total} players (min {args.min_pts} pts for retired)...\n")

    for i, p in enumerate(all_players, 1):
        bdl_id = int(p["id"])
        first = (p.get("first_name") or "").strip()
        last = (p.get("last_name") or "").strip()
        name = f"{first} {last}".strip()
        position_raw = (p.get("position") or "").strip()
        positions = [position_raw] if position_raw else []

        if not name:
            continue

        # Skip if already enriched with NBA ID (was fetched via NBA API or prior BDL run)
        existing = db.query(Player).filter(Player.name == name, Player.nba_id.isnot(None)).first()
        if existing:
            skipped_existing += 1
            continue

        print(f"[{i}/{total}] {name}", end="", flush=True)

        game_stats = fetch_season_stats(bdl_id, api_key)
        if not game_stats:
            print(" — no stats")
            errors += 1
            continue

        stats = compute_career_totals(game_stats)
        pts = stats["career_points"]

        if pts < args.min_pts:
            skipped_low += 1
            continue

        # Update existing static-seed player, or create new
        existing_static = db.query(Player).filter(Player.name == name).first()
        if existing_static:
            if existing_static.stats:
                for k, v in stats.items():
                    setattr(existing_static.stats, k, v)
            if positions and not existing_static.positions:
                existing_static.positions = positions
            db.commit()
            updated += 1
            print(f" — updated ({pts:,} pts) ✓")
        else:
            player = Player(name=name, positions=positions, active=False, headshot_url=None)
            db.add(player)
            db.flush()
            db.add(PlayerStats(player_id=player.id, **stats))
            db.commit()
            saved += 1
            print(f" — {pts:,} pts ✓")

    db.close()
    print(f"\n{'─' * 50}")
    print(f"New: {saved} | Updated: {updated} | Low stats: {skipped_low} | Errors: {errors}")
    print("\nNext step — add headshots:")
    print("  python -m app.seeds.enrich_headshots")


if __name__ == "__main__":
    main()
