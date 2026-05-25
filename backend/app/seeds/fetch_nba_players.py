"""
Fetches real NBA player data from the official NBA stats API and seeds the database.

Run from the backend/ directory:
    python -m app.seeds.fetch_nba_players

Options:
    --min-pts N     Minimum career points to include retired players (default: 3000)
    --limit N       Only process first N players (useful for testing)
    --active-only   Only fetch currently active players

Takes 10-20 minutes for a full fetch due to API rate limiting.
Progress is printed live — interrupt at any time and re-run to resume
(players already saved by nba_id are skipped).
"""
import sys
import time
import argparse

sys.path.insert(0, __file__.rsplit("/app/", 1)[0])

from app.database import engine, SessionLocal, Base
from app.models.player import Player, PlayerStats

HEADSHOT_URL = "https://cdn.nba.com/headshots/nba/latest/260x190/{nba_id}.png"
SLEEP_BETWEEN_CALLS = 0.8  # seconds — NBA API needs breathing room

# Headers that mimic a browser — required by stats.nba.com
NBA_HEADERS = {
    "Host": "stats.nba.com",
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "x-nba-stats-origin": "stats",
    "x-nba-stats-token": "true",
    "Referer": "https://www.nba.com/",
    "Connection": "keep-alive",
    "Origin": "https://www.nba.com",
}


def parse_positions(position_str: str) -> list[str]:
    mapping = {
        "Guard": ["G"],
        "Forward": ["F"],
        "Center": ["C"],
        "Guard-Forward": ["G", "F"],
        "Forward-Guard": ["F", "G"],
        "Forward-Center": ["F", "C"],
        "Center-Forward": ["C", "F"],
        "Guard-Center": ["G", "C"],
    }
    return mapping.get(position_str.strip(), [])


def fetch_career_stats(player_id: int) -> dict | None:
    from nba_api.stats.endpoints import PlayerCareerStats

    time.sleep(SLEEP_BETWEEN_CALLS)
    try:
        career = PlayerCareerStats(
            player_id=player_id,
            timeout=30,
            headers=NBA_HEADERS,
        )
        df = career.career_totals_regular_season.get_data_frame()
        if df.empty:
            return None
        row = df.iloc[0]
        return {
            "career_points": int(row.get("PTS") or 0),
            "career_assists": int(row.get("AST") or 0),
            "career_rebounds": int(row.get("REB") or 0),
            "career_3pm": int(row.get("FG3M") or 0),
            "career_blocks": int(row.get("BLK") or 0),
            "career_steals": int(row.get("STL") or 0),
        }
    except Exception as e:
        print(f"    stats error: {e}")
        return None


def fetch_player_positions(player_id: int) -> list[str]:
    from nba_api.stats.endpoints import CommonPlayerInfo

    time.sleep(SLEEP_BETWEEN_CALLS)
    try:
        info = CommonPlayerInfo(player_id=player_id, timeout=30, headers=NBA_HEADERS)
        df = info.common_player_info.get_data_frame()
        if df.empty:
            return []
        position_str = str(df.iloc[0].get("POSITION", "") or "")
        return parse_positions(position_str)
    except Exception:
        return []


def main():
    parser = argparse.ArgumentParser(description="Fetch real NBA player data")
    parser.add_argument("--min-pts", type=int, default=3000, help="Min career points for retired players (default: 3000)")
    parser.add_argument("--limit", type=int, default=None, help="Cap number of players processed, useful for testing")
    parser.add_argument("--active-only", action="store_true", help="Only fetch currently active players")
    args = parser.parse_args()

    # Use the static player list — no network call, always fast
    from nba_api.stats.static import players as static_players

    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    all_players = static_players.get_players()

    if args.active_only:
        eligible = [p for p in all_players if p["is_active"]]
    else:
        eligible = all_players  # ~5000 players; min-pts filter reduces the real fetches

    if args.limit:
        eligible = eligible[: args.limit]

    total = len(eligible)
    print(f"Processing {total} players (min {args.min_pts} pts for retired)...\n")

    saved = 0
    updated = 0
    skipped_existing = 0
    skipped_low = 0
    errors = 0

    for i, p in enumerate(eligible, 1):
        nba_id = int(p["id"])
        name = str(p["full_name"]).strip()
        is_active = bool(p["is_active"])

        # Resume support — skip if we already fetched this player via the API
        existing_by_id = db.query(Player).filter(Player.nba_id == nba_id).first()
        if existing_by_id:
            skipped_existing += 1
            continue

        print(f"[{i}/{total}] {name}", end="", flush=True)

        stats = fetch_career_stats(nba_id)
        if stats is None:
            print(" — no stats, skipping")
            errors += 1
            continue

        if not is_active and stats["career_points"] < args.min_pts:
            skipped_low += 1
            continue  # silent skip for low-stat players

        positions = fetch_player_positions(nba_id)
        headshot_url = HEADSHOT_URL.format(nba_id=nba_id)

        # Enrich a matching static-seed player rather than creating a duplicate
        existing_by_name = db.query(Player).filter(
            Player.name == name, Player.nba_id.is_(None)
        ).first()

        if existing_by_name:
            existing_by_name.nba_id = nba_id
            existing_by_name.active = is_active
            existing_by_name.headshot_url = headshot_url
            if positions:
                existing_by_name.positions = positions
            if existing_by_name.stats:
                for k, v in stats.items():
                    setattr(existing_by_name.stats, k, v)
            db.commit()
            updated += 1
            print(f" — enriched existing ✓")
        else:
            player = Player(
                nba_id=nba_id,
                name=name,
                positions=positions,
                active=is_active,
                headshot_url=headshot_url,
            )
            db.add(player)
            db.flush()
            db.add(PlayerStats(player_id=player.id, **stats))
            db.commit()
            saved += 1
            pts_str = f"{stats['career_points']:,}"
            pos_str = "/".join(positions) if positions else "?"
            print(f" — {pos_str}, {pts_str} pts ✓")

    db.close()

    print(f"\n{'─' * 50}")
    print(f"New players added : {saved}")
    print(f"Existing enriched : {updated}")
    print(f"Already complete  : {skipped_existing}")
    print(f"Below threshold   : {skipped_low}")
    print(f"Errors            : {errors}")


if __name__ == "__main__":
    main()
