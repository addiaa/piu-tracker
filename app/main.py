from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session
from .database import get_db

app = FastAPI(title="PIU Tracker")


@app.get("/")
def root():
    return {"message": "PIU Tracker API is running"}


@app.get("/health/db")
def health_db(db: Session = Depends(get_db)):
    """Confirms the app can actually reach Postgres, not just that FastAPI is up."""
    db.execute(text("SELECT 1"))
    return {"database": "connected"}
