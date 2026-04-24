from fastapi import FastAPI
from database.database import Base ,
from routers.users import router as user_router

app = FastAPI()

app.include_router(user_router)