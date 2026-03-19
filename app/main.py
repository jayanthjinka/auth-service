from fastapi import FastAPI
from app.core.database import engine, Base

import app.models.user

app = FastAPI()


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "Auth Service Running"}
