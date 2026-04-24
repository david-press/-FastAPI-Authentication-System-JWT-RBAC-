# to establish relationships

from sqlalchemy import Column , String , ForeignKey
# ForeignKey -- to establish a DB-level relationship

from sqlalchemy.orm import relationship
# relationship -- python level linkage between models

from database.database import Base

#users model

class User(Base):
    __tablename__ = "users"
    id = Column(String , primary_key = True)
    name = Column(String , nullable = False) # nullable to make it a required field

    tasks = relationship("Task" , #target model
                         back_populates="users" , #links to Task.users
                         cascade= "all , delete" #delete children if head is deleted
                           )
    
# task model
class Task(Base):
    __tablename__ = "tasks"
    id = Column(String , primary_key = True)
    title = Column(String , nullable = False) # nullable to make it a required field

    user_id = Column(String , ForeignKey("users.id")) # ForeignKey enforces that task mut belong to a valid user

    tasks = relationship("Task" , #target model
                         back_populates="users" , #links to Task.users
                         cascade= "all , delete" #delete children if head is deleted
                           )
    
