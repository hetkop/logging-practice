import logging

from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database import get_db
from app.routers import projects

logger = logging.getLogger("TaskFlow.Main")

app = FastAPI(title="TaskFlow API")
app.include_router(projects.router, prefix="/v1/projects", tags=["projects"])


@app.get("/health")
def health(db: Session = Depends(get_db)) -> dict[str, str]:
    logger.info("Health check requested")
    try:
        db.execute(text("SELECT 1"))
        logger.debug("Database is up")
        return {"status": "ok", "database": "up"}
    except Exception as e:
        logger.critical(f"Database check failed: {e}")
        return {"status": "error", "database": "down"}
