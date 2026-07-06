# CityReport — Smart-City Issue Tracker

A full-stack **civic-reporting platform**: citizens submit city problems (potholes, broken lights, garbage…) through a REST API, an **LLM automatically classifies and prioritises** each report, and administrators triage everything through an interactive analytics dashboard. Fully **Dockerised**.

> **Stack:** Python · Flask (REST API) · Streamlit (dashboard) · SQLite · Groq LLM · pandas · plotly · Docker

---

## System Architecture

| Component | Technology | Role |
|---|---|---|
| **Backend / REST API** | Flask | Public, anonymous citizen-facing API |
| **Admin Dashboard** | Streamlit (multipage) | Analytics & triage for administrators |
| **Database** | SQLite | Reports, categories, statuses, status history |
| **AI subsystem** | Groq API (Llama 3.3 70B) | Auto-categorisation & priority scoring |
| **External APIs** | OpenWeatherMap, Nominatim | Weather context & reverse-geocoding of coordinates |
| **Analytics** | pandas, plotly | KPIs, distributions, resolution-time charts, map |
| **Packaging** | Docker Compose | One-command reproducible deployment |

---

## Highlights

**LLM-powered triage.** On every new report, the system sends the title and description to a Groq-hosted Llama model with a strict JSON-schema prompt, which returns a category (1–5) and a priority (Low/Medium/High). If the key is missing or the call fails, the system **degrades gracefully** to safe fallback values instead of breaking — a deliberate reliability choice.

**Automatic enrichment.** Incoming coordinates are reverse-geocoded to a human-readable address (Nominatim), and the dashboard pulls live weather for each report's location (OpenWeatherMap).

**A real REST API**, not just CRUD — 6 endpoints including submission, filtered search, per-ticket tracking, citizen updates, photo upload, and upvoting. A Postman collection is included for testing.

**Analytics that answer questions:** KPIs by category and status, resolution-time analysis built from a modelled `status_history` table (time-series of state transitions), distributions, and a geospatial map of reports.

---

## REST API

Base URL: `http://127.0.0.1:5000` — no authentication (public citizen API).

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/problems` | Submit a report → returns a `ticket_id` |
| `GET` | `/api/problems` | Search & filter (category, status, date range, sort) |
| `GET` | `/api/problems/<ticket_id>` | Track a specific report |
| `PUT` | `/api/problems/<ticket_id>` | Update the description |
| `POST` | `/api/problems/<ticket_id>/photo` | Upload a photo |
| `POST` | `/api/problems/<ticket_id>/upvote` | Upvote a report |

---

## Running with Docker (recommended)

```bash
# 1. Create a .env file in the project root (see .env.example):
#    GROQ_API_KEY=your_key
#    OWM_API_KEY=your_key

# 2. Start everything
docker-compose up --build
```

| Service | URL |
|---|---|
| REST API (Flask) | http://localhost:5000 |
| Admin Dashboard (Streamlit) | http://localhost:8501 |

On first launch the database is initialised and seeded with 22 realistic sample reports (incl. a modelled status-change history so the analytics have something to show).

> **Note:** API keys are read from `.env`, which is **git-ignored** and never committed. `.env.example` documents the required variables.

---

## Running Locally (without Docker)

```bash
python -m venv venv && venv\Scripts\activate   # Windows
pip install -r requirements.txt
python src/database/db.py        # init DB
python seed_data.py              # load sample data
python run.py                    # start Flask API      (terminal 1)
streamlit run dashboard.py       # start dashboard      (terminal 2)
```

---

## Why This Project

It's a complete product slice: a designed **REST API**, a real **database schema** with history tracking, **third-party API integration**, an **LLM in a production-style fallback pattern**, **data analytics/visualisation**, and **containerisation** — the end-to-end skills of turning raw input into decisions and dashboards.

---

*Co-authored academic project — MSc in Information Systems, University of Piraeus.*
