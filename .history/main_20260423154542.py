from fastapi import FastAPI
from routers.users import router as user_

app = FastAPI()