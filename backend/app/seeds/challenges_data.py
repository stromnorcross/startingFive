from datetime import date, timedelta

START_DATE = date(2025, 5, 1)

CHALLENGES = [
    {"category": "career_points",   "target_number": 75000},
    {"category": "career_assists",  "target_number": 30000},
    {"category": "career_rebounds", "target_number": 55000},
    {"category": "career_3pm",      "target_number": 8000},
    {"category": "career_blocks",   "target_number": 8000},
    {"category": "career_steals",   "target_number": 10000},
    {"category": "career_points",   "target_number": 100000},
    {"category": "career_assists",  "target_number": 20000},
    {"category": "career_rebounds", "target_number": 40000},
    {"category": "career_3pm",      "target_number": 5000},
    {"category": "career_blocks",   "target_number": 5000},
    {"category": "career_steals",   "target_number": 7500},
    {"category": "career_points",   "target_number": 60000},
    {"category": "career_assists",  "target_number": 25000},
    {"category": "career_rebounds", "target_number": 65000},
    {"category": "career_3pm",      "target_number": 10000},
    {"category": "career_blocks",   "target_number": 10000},
    {"category": "career_steals",   "target_number": 12500},
    {"category": "career_points",   "target_number": 85000},
    {"category": "career_assists",  "target_number": 35000},
    {"category": "career_rebounds", "target_number": 50000},
    {"category": "career_3pm",      "target_number": 6000},
    {"category": "career_blocks",   "target_number": 6000},
    {"category": "career_steals",   "target_number": 8500},
    {"category": "career_points",   "target_number": 50000},
    {"category": "career_assists",  "target_number": 15000},
    {"category": "career_rebounds", "target_number": 45000},
    {"category": "career_3pm",      "target_number": 7000},
    {"category": "career_blocks",   "target_number": 7000},
    {"category": "career_steals",   "target_number": 9000},
    {"category": "career_points",   "target_number": 90000},
    {"category": "career_assists",  "target_number": 40000},
    {"category": "career_rebounds", "target_number": 60000},
    {"category": "career_3pm",      "target_number": 9000},
    {"category": "career_blocks",   "target_number": 9000},
    {"category": "career_steals",   "target_number": 11000},
    {"category": "career_points",   "target_number": 70000},
    {"category": "career_assists",  "target_number": 22000},
    {"category": "career_rebounds", "target_number": 70000},
    {"category": "career_3pm",      "target_number": 4000},
    {"category": "career_blocks",   "target_number": 4000},
    {"category": "career_steals",   "target_number": 6000},
    {"category": "career_points",   "target_number": 80000},
    {"category": "career_assists",  "target_number": 28000},
    {"category": "career_rebounds", "target_number": 35000},
    {"category": "career_3pm",      "target_number": 3000},
    {"category": "career_blocks",   "target_number": 12000},
    {"category": "career_steals",   "target_number": 5000},
    {"category": "career_points",   "target_number": 95000},
    {"category": "career_assists",  "target_number": 18000},
    {"category": "career_rebounds", "target_number": 75000},
    {"category": "career_3pm",      "target_number": 11000},
    {"category": "career_blocks",   "target_number": 11000},
    {"category": "career_steals",   "target_number": 13000},
    {"category": "career_points",   "target_number": 55000},
    {"category": "career_assists",  "target_number": 32000},
    {"category": "career_rebounds", "target_number": 80000},
    {"category": "career_3pm",      "target_number": 2500},
    {"category": "career_blocks",   "target_number": 3000},
    {"category": "career_steals",   "target_number": 4000},
]


def get_challenges_with_dates():
    result = []
    for i, challenge in enumerate(CHALLENGES):
        challenge_date = START_DATE + timedelta(days=i)
        result.append({
            "date": challenge_date,
            "category": challenge["category"],
            "target_number": challenge["target_number"],
            "puzzle_number": i + 1,
        })
    return result
