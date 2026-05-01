import uuid

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from jose import jwt, JWTError

from core.security import (
    ALGORITHM,
    SECRET_KEY,
    create_access_token,
    hash_password,
    verify_password
)

from dependency.dependency import Oauth2_scheme  # extracts token from request header
from database.database import session_local
from models.model import User, Task

router = APIRouter()

# -------------------------
# DATABASE DEPENDENCY
# -------------------------

def get_db():
    """
    Creates and closes DB session per request.
    """
    db = session_local()
    try:
        yield db
    finally:
        db.close()

# -------------------------
# SIGNUP (CREATE USER)
# -------------------------

@router.post("/signup")
def signup(name: str, password: str, db: Session = Depends(get_db)):

    # check if user already exists
    existing_user = db.query(User).filter(User.name == name).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    # hash password securely
    hashed_password = hash_password(password)

    # create user record
    user = User(
        id=str(uuid.uuid4()),
        name=name,
        password=hashed_password
    )

    # save to database
    db.add(user)
    db.commit()
    db.refresh(user)

    return {"message": "User created successfully"}

# -------------------------
# LOGIN (AUTHENTICATION)
# -------------------------

@router.post("/login")
def login(name: str, password: str, db: Session = Depends(get_db)):

    # find user by name
    user = db.query(User).filter(User.name == name).first()

    if not user:
        raise HTTPException(status_code=400, detail="Invalid credentials")

    # verify password
    if not verify_password(password, user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    # create JWT token with user identity
    token = create_access_token({"sub": user.id})

    return {"access_token": token, "token_type": "bearer"}

# -------------------------
# GET CURRENT USER (PROTECTED)
# -------------------------

def get_current_user(
    token: HTTPAuthorizationCredentials = Depends(Oauth2_scheme),
    db: Session = Depends(get_db)
):
    """
    Extracts user from JWT token.
    This replaces passing user_id in URL.
    """

    try:
        actual_token = token.credentials 
        payload = jwt.decode(actual_token, SECRET_KEY, algorithms=[ALGORITHM])

        user_id = payload.get("sub")

        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")

    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user

# -------------------------
# CREATE TASK (AUTH REQUIRED)
# -------------------------

@router.post("/tasks")
def create_task(
    title: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Creates task linked to authenticated user.
    """

    task = Task(
        id=str(uuid.uuid4()),
        title=title,
        user_id=current_user.id
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    return task

# -------------------------
# GET MY TASKS (AUTH REQUIRED)
# -------------------------

@router.get("/tasks")
def get_my_tasks(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Returns only tasks belonging to logged-in user.
    """

    return db.query(Task).filter(Task.user_id == current_user.id).all()

# -------------------------
# DELETE TASK (SECURED)
# -------------------------

@router.delete("/tasks/{task_id}")
def delete_task(
    task_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Deletes only tasks owned by current user.
    """

    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == current_user.id
    ).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(task)
    db.commit()

    return {"message": "Task deleted"}