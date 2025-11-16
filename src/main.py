import fastapi
from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, select
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session, DeclarativeBase
app =fastapi.FastAPI()

class Base(DeclarativeBase):
    ...
DATABASE_URL = "sqlite:///./prod.db"  # основная база
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)

Base.metadata.create_all(bind=engine)


def get_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
@app.get('/')
def get_hello():
 return {"data":"Hello"}

class UserCreate(BaseModel):
    name:str
@app.post("/users/")
def create_user(user: UserCreate, db: Session = Depends(get_session)):
    user = User(name=user.name)
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"id": user.id, "name": user.name}


@app.get("/users")
def get_users( db: Session = Depends(get_session)):
    data = db.scalars(select(User))
    return data.all()
