import pytest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from src.main import app, Base, get_session, User
from fastapi.testclient import TestClient
TEST_DATABASE_URL = "sqlite:///./tests.db"
engine = create_engine(TEST_DATABASE_URL)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base.metadata.drop_all(bind=engine)

Base.metadata.create_all(bind=engine)

@pytest.fixture
def db_session():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture
def client(db_session):

 app.dependency_overrides[get_session] = lambda:db_session
 with  TestClient(app) as c:
     yield c
 app.dependency_overrides.clear()
