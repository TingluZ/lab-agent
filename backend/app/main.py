from fastapi import FastAPI
from app.models.user import User
from app.database import Base, engine
from app.api import api

Base.metadata.create_all(bind=engine)  # automatically create database table

app = FastAPI()
app.include_router(api)


@app.get("/")
def root():
    return {"message": "FastAPI is running"}
