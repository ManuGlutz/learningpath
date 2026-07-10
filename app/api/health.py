import logging

from fastapi import APIRouter, Depends, Response
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.db import get_db

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/health", tags=["health"])


@router.get("")
def health_check() -> dict[str, str]:
    """Liveness: beantwortet nur, ob der Prozess läuft — ohne DB-Zugriff."""
    return {"status": "ok"}


@router.get("/ready")
def readiness_check(response: Response, db: Session = Depends(get_db)) -> dict[str, str]:
    """Readiness: prüft zusätzlich, ob die Datenbank erreichbar ist — für Monitoring/
    Orchestrierung (z.B. Load-Balancer-Healthcheck), nicht für die reine Prozess-Liveness.
    """
    try:
        db.execute(text("SELECT 1"))
    except SQLAlchemyError:
        logger.exception("Readiness-Check: Datenbank nicht erreichbar")
        response.status_code = 503
        return {"status": "unavailable"}
    return {"status": "ready"}
