from sqlalchemy import create_engine 
#to create engine and establish connections to DB 
from sqlalchemy.orm import sessionmaker , declarative_base
# sessionmaker -- factory for DB sessions
# declarative_base - base class for all ORM models

Database_url = "sqlite:///./data.db" # this is an sqlite filebased db

engine = create_engine(Database_url , connect_args= {"check_same_threads" : False} )
# connect_args needed for sqlite + fastapi threading

session_local = sessionmaker(bind=engine , autoflush = False , autocommit = False)
# autoflush = False -- avoid premature writes
#autocommit = False explicit commit control

Base = declarative_base() # base class for models

