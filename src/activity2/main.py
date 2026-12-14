
import os

from fastapi import FastAPI
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://appuser:apppassword@localhost:5432/activitydb",
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

app = FastAPI(
    title="Activity2 FastAPI Docker Application",
    description="FastAPI application with PostgreSQL integration",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "FastAPI application is running",
        "database": "PostgreSQL",
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/db-health")
def database_health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {"database": "connected", "status": "healthy"}

    except SQLAlchemyError:
        return {"database": "disconnected", "status": "unhealthy"}
