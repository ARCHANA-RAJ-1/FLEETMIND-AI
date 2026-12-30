
from fastapi import FastAPI
from app.db_status import get_database_config_status
# Create FastAPI application
app = FastAPI(
    title="FLEETMIND AI",
    description="AI-powered Intelligent Fleet Management System",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to FLEETMIND AI!",
        "status": "Running",
        "project": "AI-powered Fleet Management"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "FLEETMIND AI"
    }
@app.get("/database-status")
def database_status():
    return get_database_config_status()