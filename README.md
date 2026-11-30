# OurBike

A peer-to-peer bike rental and ride-sharing platform built for CSC445 (Software Engineering) at IUB. Bike owners list their vehicles, renters book them, and passengers hitch rides with renters for a small fare. The app is installable as a PWA (it appears as "OurRide" on the home screen).

## Features

**Owner**
- Create and manage bike listings (hourly rate, wear-and-tear rate, schedule, maximum radius, photo)
- Auto-accept option for booking requests
- Review incoming requests, track earnings, view ratings

**Renter**
- Browse and save bikes, send booking requests, view past trips and ratings
- Photo capture at the start and end of a trip
- Live bike tracking on a map
- Offer rides to passengers and earn from hitchhike fares

**Passenger**
- Search for nearby rides, send ride requests, accept counter-offers
- Chat with the renter

**Shared**
- Demo login for each role, plus Google OAuth
- In-app chat, profile page, earnings and payout tracking (Cash, bKash, Nagad, In-App Wallet)

## Tech stack

| Layer | Technology |
|-------|------------|
| Frontend | React 19, Vite 5, React Router 7, Leaflet / React-Leaflet, Lucide icons, vite-plugin-pwa |
| Backend | FastAPI, SQLAlchemy 2, Pydantic 2, Uvicorn |
| Database | PostgreSQL (falls back to SQLite `ourbike.db` if unavailable) |
| Cloud | Supabase (auth, earnings and hitchhike ledger with row-level security) |

## Project structure

```
.
├── backend/
│   ├── main.py            # FastAPI app and routes
│   ├── models.py          # SQLAlchemy models
│   ├── schemas.py         # Pydantic schemas
│   ├── crud.py            # Database operations
│   ├── database.py        # Engine/session setup (Postgres -> SQLite fallback)
│   ├── requirements.txt
│   └── ourbike.db         # Local SQLite database
├── frontend/
│   ├── src/
│   │   ├── pages/         # owner/, renter/, passenger/, Chat, Profile, Landing, DemoLogin
│   │   ├── components/    # Nav bars, cards, BikeTrackerMap, InstallPrompt, ui/
│   │   ├── context/       # AuthContext
│   │   ├── hooks/         # useLocationBroadcast
│   │   └── lib/           # supabaseClient, api, locationBroadcast
│   ├── .env.example
│   └── package.json
├── supabase/migrations/   # hitchhike_transactions and renter_earnings tables
└── ui/                    # Screenshots and methodology diagrams
```

## Getting started

### Prerequisites

- Node.js 18+ and npm
- Python 3.10+
- (Optional) PostgreSQL and a Supabase project

### 1. Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

The API runs at `http://localhost:8000` and interactive docs are at `http://localhost:8000/docs`.

To use PostgreSQL, set `DATABASE_URL` before starting. If the connection fails, the app falls back to SQLite automatically.

```bash
export DATABASE_URL=postgresql://postgres:postgres@localhost:5432/ourbike
```

To load sample data (an owner, a renter, a passenger and a listing), send a POST request to `/seed`:

```bash
curl -X POST http://localhost:8000/seed
```

### 2. Frontend

```bash
cd frontend
cp .env.example .env.local
# edit .env.local with your Supabase project values
npm install
npm run dev
```

Environment variables:

```
VITE_SUPABASE_URL=https://YOUR_PROJECT_REF.supabase.co
VITE_SUPABASE_ANON_KEY=YOUR_ANON_KEY
```

Open the URL Vite prints (usually `http://localhost:5173`). Visit `/demo` to log in as an owner, renter or passenger without creating an account.

Other scripts: `npm run build`, `npm run preview`, `npm run lint`.

### 3. Supabase schema

Apply the migration in `supabase/migrations/` (for example with the Supabase SQL editor or CLI) to create the `hitchhike_transactions` and `renter_earnings` tables.

## API overview

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/users/` | Create a user |
| GET | `/users/` | List users |
| GET | `/users/{user_id}` | Get a user |
| POST | `/users/{user_id}/listings/` | Create a listing for an owner |
| GET | `/listings/` | List all listings |
| POST | `/bookings/` | Create a booking |
| GET | `/users/{user_id}/bookings/` | A user's bookings |
| PUT | `/bookings/{booking_id}/status` | Update booking status |
| POST | `/passenger-trips/` | Create a passenger trip |
| GET | `/users/{user_id}/passenger-trips/` | A user's passenger trips |
| POST | `/seed` | Load sample data |

## Data model

- `users`: name, email, role (owner / renter / passenger), rating
- `listings`: belongs to an owner; vehicle details, rates, availability, schedule, radius
- `bookings`: links a listing and a renter; status, fares, start and end times, pickup location
- `passenger_trips`: links a passenger, a renter and a booking; pickup, dropoff, fare, status

## Screenshots

See the `ui/` folder for screenshots of earnings, requests, bike browsing, ratings and the project methodology workflow.

## Notes

- The frontend currently reads and writes most data through Supabase (`frontend/src/lib/api.js`), while the FastAPI backend has its own SQLAlchemy models. Aligning the two is a planned next step.
- `allow_origins=["*"]` is set for CORS in `backend/main.py`. Restrict it before any real deployment.

## License

Academic project for CSC445, IUB. Add a license here if you plan to publish it.
