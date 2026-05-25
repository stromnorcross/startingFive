# Starting 5 🏀

A daily NBA stats guessing game. Pick 5 NBA players whose combined career stats hit the target number.

## Quick Start (Local — no Docker)

### Backend

```bash
cd backend

# Create virtual env
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install deps
pip install -r requirements.txt

# Seed the database (SQLite by default — no setup needed)
python -m app.seeds.seed

# Start the API
uvicorn app.main:app --reload --port 8000
```

API is live at http://localhost:8000  
Swagger docs at http://localhost:8000/docs

---

### Frontend

```bash
cd frontend

# Install deps
npm install

# Copy env
cp .env.local.example .env.local

# Start dev server
npm run dev
```

App is live at http://localhost:3000

---

## Quick Start (Docker)

```bash
docker-compose up --build
```

App: http://localhost:3000  
API: http://localhost:8000

---

## Project Structure

```
startingFive/
├── frontend/                  # Next.js 14 app
│   └── src/
│       ├── app/               # App router (layout, page)
│       ├── components/        # GameBoard, PlayerSearch, LineupSlots, RunningTotal, ResultsCard
│       ├── lib/               # api.ts, utils.ts
│       └── types/             # TypeScript types
│
├── backend/                   # FastAPI app
│   └── app/
│       ├── main.py            # App entry point + CORS
│       ├── database.py        # SQLAlchemy setup
│       ├── models/            # Player, PlayerStats, DailyChallenge, Submission
│       ├── schemas/           # Pydantic request/response models
│       ├── routers/           # /api/players, /api/challenges, /api/submissions
│       └── seeds/             # 80+ NBA players + 60 daily challenges
│
└── docker-compose.yml         # Full stack with PostgreSQL
```

---

## Stat Categories

| Category | Key |
|---|---|
| Career Points | `career_points` |
| Career Assists | `career_assists` |
| Career Rebounds | `career_rebounds` |
| Career 3-Pointers Made | `career_3pm` |
| Career Blocks | `career_blocks` |
| Career Steals | `career_steals` |

---

## Scoring

| Difference from Target | Label |
|---|---|
| 0 | PERFECT |
| ≤ 0.1% | ELITE |
| ≤ 0.5% | GREAT |
| ≤ 2% | GOOD |
| ≤ 5% | DECENT |
| ≤ 10% | CLOSE |
| > 10% | MISS |

---

## Switching to PostgreSQL

Set your `.env` in the backend:

```
DATABASE_URL=postgresql://user:password@localhost:5432/starting5
```

Uncomment `psycopg2-binary` in `requirements.txt` and reinstall.

---

## Tech Stack

- **Frontend**: Next.js 14, React, TypeScript, Tailwind CSS
- **Backend**: FastAPI, SQLAlchemy, Pydantic
- **Database**: SQLite (dev) / PostgreSQL (prod)
- **Hosting**: Vercel (frontend) + Railway/Fly.io (backend)
