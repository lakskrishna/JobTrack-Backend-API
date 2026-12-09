# 💼 JobTrack – Smart Job Application & Interview Tracking Backend API

JobTrack is a robust, production-grade RESTful backend service built to streamline and manage the end-to-end job hunting, application tracking, and interview preparation workflow. Engineered with **FastAPI**, **SQLAlchemy ORM**, **Pydantic v2**, and **SQLite/PostgreSQL**, this backend features clean architecture, relational database integrity, secure JWT authentication, and a real-time analytics dashboard.

---

## 🚀 Key Engineering Highlights

- **FastAPI Core Architecture:** Highly concurrent, async-capable REST API structured around Controller-Router-Service design principles.
- **Normalized Database Design:** Relational database schema with strict foreign key constraints, cascade deletes, and composite indexes modeling `User (1)` ➔ `Job Applications (N)` ➔ `Interview Rounds (N)`.
- **State Machine Workflow:** Enforces controlled transitions across job application states: `Wishlist` ➔ `Applied` ➔ `Interviewing` ➔ `Offer` ➔ `Rejected`.
- **JWT & Row-Level Data Security:** Authentication via JWT access tokens, password hashing using `bcrypt`, and secure middleware ensuring strict resource isolation per user.
- **Real-Time Analytics Engine:** Optimized database aggregation queries returning pipeline funnel metrics, conversion statistics, and upcoming interview schedules.
- **Interactive OpenAPI Documentation:** Automated Swagger UI (`/docs`) and ReDoc (`/redoc`) with strict request/response validation via Pydantic.

---

## 🏗️ System Architecture & Database Design

```text
[ Client / Postman / Frontend ] ──► [ JWT Authentication Middleware ]
                                              │
                                              ▼
                                     [ FastAPI Routers ]
                                              │
                    ┌─────────────────────────┴─────────────────────────┐
                    ▼                                                   ▼
         [ Service Layer Logic ]                             [ Analytics Aggregator ]
     (User, Job Applications, Interviews)                       (Pipeline Funnel Queries)
                    │                                                   │
                    └─────────────────────────┬─────────────────────────┘
                                              ▼
                                 [ Database: SQLite/PostgreSQL ]
                                       ├── users (id, email, hashed_password, full_name)
                                       ├── job_applications (id, user_id, company, status, salary, etc.)
                                       └── interviews (id, job_id, round_name, scheduled_at, completed)
🛠️ Technology Stack
Backend Framework: FastAPI (Python 3.10+)

ASGI Server: Uvicorn

ORM / Database: SQLAlchemy (v2.0) & SQLite (easily configurable to PostgreSQL)

Data Validation: Pydantic (v2.6+)

Security: Passlib (bcrypt), PyJWT / Python-Jose

Testing Suite: PyTest, HTTPX

Containerization: Docker

📂 Project Structure
Plaintext
JobTrack-Backend-API/
├── app/
│   ├── routers/
│   │   ├── auth.py           # User Registration, JWT Login, Profile Management
│   │   ├── jobs.py           # Job Application CRUD & Status Transitions
│   │   ├── interviews.py     # Multi-round Interview Scheduling & Status Updates
│   │   └── analytics.py      # Real-time Dashboard Funnel Metrics
│   ├── services/             # Decoupled business logic layer
│   ├── database.py           # SQLAlchemy Engine, SessionLocal & get_db Dependency
│   ├── models.py             # SQLAlchemy DB Models (User, JobApplication, Interview)
│   ├── schemas.py            # Pydantic Schemas for validation & serialization
│   ├── security.py           # Password hashing (bcrypt) & JWT token handling
│   └── main.py               # Application entry point, CORS middleware & table generation
├── tests/                    # PyTest Unit & Integration testing suite
│   ├── test_auth.py
│   ├── test_jobs.py
│   └── test_interviews.py
├── Dockerfile                # Docker Container Configuration
├── requirements.txt          # Python Package Dependencies
└── README.md                 # Project Documentation
🚦 API Endpoints Quick Reference
🔐 Authentication (/auth)
POST /auth/register - Register a new user account

POST /auth/login - Authenticate user & issue JWT Bearer Token

GET /auth/me - Fetch authenticated user profile

💼 Job Applications (/jobs)
POST /jobs/ - Track a new job application

GET /jobs/ - List user's job applications (supports filtering by status_filter)

GET /jobs/{job_id} - Retrieve details of a specific job application & interview rounds

PUT /jobs/{job_id} - Update job details, status, salary, and notes

DELETE /jobs/{job_id} - Delete job application (cascades and deletes associated interviews)

📅 Interview Management (/interviews)
POST /interviews/ - Schedule an interview round (Screening, Technical, Managerial, HR)

GET /interviews/ - List upcoming and completed interviews

PATCH /interviews/{interview_id}/complete - Mark interview round as completed with feedback notes

📊 Dashboard Analytics (/analytics)
GET /analytics/dashboard - Get pipeline metrics (Total, Wishlist, Applied, Interviewing, Offer, Rejected, Upcoming Interviews)

⚙️ Installation & Local Setup
1. Clone the repository:
Bash
git clone [https://github.com/laksk](https://github.com/laksk)
