# Backend Engineering Training Project (FastAPI + SQLAlchemy + Alembic)

This project is a progressive backend engineering system built during structured training. It evolves from file-based storage to a full relational database system using SQLAlchemy ORM and Alembic migrations.

---

# 🚀 Tech Stack

- FastAPI — API framework
- SQLAlchemy — ORM (Object Relational Mapper)
- Alembic — Database migrations tool
- SQLite — Database engine (development)
- Pydantic — Data validation

---

# 📌 Project Overview

The system was built in phases:

## Phase 1 — File-Based API
- JSON file storage (`file.json`)
- Basic CRUD operations
- Simple user + order structure

## Phase 2 — Database Integration
- Replaced JSON with SQLite
- Introduced SQLAlchemy ORM
- Implemented relationships (User → Task)
- Added Alembic migrations
- Implemented filtering, pagination, and search
- Introduced async programming concepts

---

# 🧠 Core Features

## User System
- Create user
- Retrieve user by ID
- Delete user (with or without tasks)

## Task System
- Create task linked to user
- Retrieve tasks
- Delete task by ID
- Filter tasks by title

## Relationships
- One-to-Many:
  - One User → Many Tasks
- Implemented using:
  - `ForeignKey`
  - `relationship()`

---

# 🗄️ Database Structure

## Users Table
- id (Primary Key)
- name

## Tasks Table
- id (Primary Key)
- title
- user_id (Foreign Key → users.id)

---

# 🔥 Key Concepts Learned
##1. ORM (Object Relational Mapping)
Instead of SQL:
```sql
SELECT * FROM users;

##2. Relationships
User.tasks ↔ Task.user

##3. Query Filtering
db.query(Task).filter(
    Task.title.ilike(f"%keyword%")
).all()

##4. Pagination
.offset(skip).limit(limit)

⚠️ ERRORS ENCOUNTERED & FIXES:
###1. No such table error- sqlite3.OperationalError: no such table: users
fix: Base.metadata.create_all(bind=engine)

###2. Relationship mapper error - has no property 'users'
fix: User.tasks ↔ Task.user

###3. LIKE / ILIKE error - wrong column type or misuse
fix: Task.title.ilike(f"%keyword%")

###4. Alembic KeyError ('url') -Cause: spacing error in config
fix: sqlalchemy.url = sqlite:///./data.db

🛠️ ALEMBIC (DATABASE MIGRATIONS)
STEP 1 — Initialize : alembic init alembic

STEP 2 — Configure DB: (edit alembic.ini) sqlalchemy.url = sqlite:///./data.db

STEP 3 — Connect Models: (Edit alembic/env.py)
from app.database.database import Base
from app import models

target_metadata = Base.metadata

STEP 4 — Create Migration:
alembic revision --autogenerate -m "create tables"

STEP 5 — Apply Migration:
alembic upgrade head

🧠 ARCHITECTURE FLOW
FastAPI (API Layer)
        ↓
SQLAlchemy (ORM Layer)
        ↓
SQLite (Database Layer)
        ↓
Alembic (Schema Management Layer)


📌 WHAT THIS PROJECT TEACHES
Real database design (not file storage)
ORM abstraction over SQL
Relationship modeling (1 → many)
Schema evolution using migrations
API design with validation
Debugging backend systems

project structure:
├───.history
│   ├───alembic
│   ├───database
│   ├───models
│   └───routers
├───alembic
│   ├───versions
│   │   └───__pycache__
│   └───__pycache__
├───database
│   └───__pycache__
├───models
│   └───__pycache__
├───routers
│   └───__pycache__
└───__pycache__

⚙️ HOW TO RUN PROJECT
- Install dependencies >> pip install fastapi uvicorn sqlalchemy alembic
- Start server >> uvicorn main:app --reload
- Open Swagger UI >> http://127.0.0.1:8000/docs
- To check the database created (data.db) , install DB Browser (SQLite) app , then open the database file from the app