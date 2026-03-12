# QazaqSpeak — Kazakh for Uzbek Learners

Production-oriented full-stack platform for teaching real-life Kazakh to Uzbek speakers.

## Stack

- **Frontend:** Next.js 14 (App Router, TypeScript)
- **Backend:** FastAPI + SQLAlchemy
- **Database:** PostgreSQL
- **Auth:** JWT (access token)
- **Infra:** Docker Compose

## Features

- Email/password auth: register, login, profile update, logout (token based), password reset request/confirm
- Personal dashboard: XP, level, streak, saved words, completed lessons
- 5000+ Kazakh dictionary dataset seeding script
- Vocabulary search, filtering, and user-generated word submission
- Grammar lessons with explanations/examples/exercises
- Real-life dialogues API
- Kazakh ↔ Uzbek smart translator (formal + spoken output)
- Flashcards with spaced repetition fields
- Duolingo-style gamification (XP, level progression, streak)
- Full light + dark "devil mode" themes

## Quick start

```bash
docker compose up --build
```

Services:

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/docs
- Postgres: localhost:5432

## Local development

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Seed 5000+ vocabulary entries

```bash
cd backend
python -m app.scripts.seed_vocabulary
```

This script generates category-based vocabulary with:
- Cyrillic word
- Latin transcription
- Uzbek translation
- placeholder audio path
- example sentence + translation
- category + difficulty

## API overview

- `POST /api/auth/register`
- `POST /api/auth/login`
- `POST /api/auth/reset/request`
- `POST /api/auth/reset/confirm`
- `GET /api/users/me`
- `PUT /api/users/me`
- `GET /api/dashboard/overview`
- `GET /api/vocab/words`
- `POST /api/vocab/user-words`
- `POST /api/translator/translate`
- `GET /api/grammar/lessons`
- `GET /api/dialogues`
- `GET /api/flashcards/review`
- `POST /api/flashcards/review/{id}`

## Scalability notes

- API structured by routers/services for future microservice split
- Seed/data scripts are idempotent
- Frontend isolates API client in `lib/api.ts`
- Ready to extend with Redis queues, speech APIs, and mobile clients
