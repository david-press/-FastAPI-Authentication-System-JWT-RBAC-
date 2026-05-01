import uuid
from fastapi import APIRouter , Depends ,HTTPException
from jose import JWTError , jwt
from sqlalchemy.orm import Session , joinedload # joinedload for optimized query --> 1 JOIN query total
from core.security import ALGORITHM, SECRET_KEY, create_access_token, hash_password, verify_password
from dependency.dependency import Oauth2_scheme
from database.database import session_local
from models.model import User , Task

router  = APIRouter()

# DB session dependency

def get_db():
    db= session_local() # open session
    try:
        yield db # to give tje session to endpoint
    finally:
        db.close()    

@router.post("/signup")
def signup(name: str, password: str, db: Session = Depends(get_db)):

    # Check if user exists
    existing_user = db.query(User).filter(User.name == name).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    try:
        hashed_password = hash_password(password)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    user = User()
        id=str(uuid.uuid4()),
        name=name,
        password=hashed_password  # FIXED naming
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return {
        "id": user.id,
        "name": user.name
    }

@router.post("/users/{user_id}/tasks")
def create_task(user_id : str , title : str , db : Session = Depends(get_db)):
    task = Task(
        id = str(uuid.uuid4()) , 
        title = title,
        user_id = user_id # links User via ForeignKey
    )

    db.add(task) 
    db.commit() 
    db.refresh(task) 

    return task

@router.get("/users/{user_id}/login") # optimized quert
def login(user_id : str , password : str ,db: Session = Depends(get_db)):
    user = db.query(User).options(joinedload(User.tasks)).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=400 , detail = "Invalid credentials")
    
    if not verify_password(password , user.password):
        raise HTTPException(status_code=400 , detail = "Invalid credentials")
    
    token = create_access_token({"sub" : user.id})

    return {user ,
             token}

#GET CURRENT user
@router.get("/current_user/{user_id}")
def get_current_task(user_id : str ,token : str = Depends(Oauth2_scheme) , db:Session = Depends(get_db)):
    try:
        jwt.decode(token , SECRET_KEY , algorithm = [ALGORITHM] )
    except JWTError:
        raise HTTPException(status_code= 401 , detail = "Invalid token")
    
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code= 401 )
    
    return user     

@router.get("/tasks")  # pagination 
def get_tasks(skip : int = 0 , limit : int = 10 , db: Session = Depends(get_db)):
    return db.query(Task)\
    .offset(skip)\
    .limit(limit)\
    .all()

@router.get("/tasks/filter") #filtering
def filter_task(keyword : str , db: Session = Depends(get_db)):
    return db.query(Task).filter(Task.title.like(f"%{keyword}%")).all()

#filter(....)applies condition to sql query
#Task.user -- columns being searched
#ilike(f"%{keyword}%") --sql wildcard match , searches for word anywhere

@router.delete("/tasks/{task_id}")
def delete_task(task_id : str , db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        raise HTTPException(status_code= 404 , detail = "Task not found")
    
    db.delete(task)
    db.commit()

    return {"message" : "Task deleted successfully"}

    
            