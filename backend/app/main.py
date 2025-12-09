from fastapi import FastAPI
from .database import engine, Base
from .routes import auth

def create_tables():
    Base.metadata.create_all(bind=engine)

app = FastAPI(title="ServiceHub - Backend (MVP)")

app.include_router(auth.router)

@app.on_event("startup")
def on_startup():
    create_tables()
