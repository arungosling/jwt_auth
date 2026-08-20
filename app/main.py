from fastapi import FastAPI
from sqlmodel import SQLModel

from app.database import engine
from app.models.user import User
from app.routers.auth import router as auth_router


app = FastAPI()

app.include_router(auth_router)


@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)


@app.get("/")
def home():
    return {"message": "Hello Arun"}