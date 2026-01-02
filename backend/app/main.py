from fastapi import FastAPI
from app.database import Base, engine
from app import models  # This ensures SQLAlchemy sees your Product and Sale models

# Create all tables in the database (if they don't exist)
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Smart Inventory & Demand Tracker",
    version="1.0.0"
)

# Health check endpoint
@app.get("/")
def health_checker():
    return {"status": "Backend running successfully"}
