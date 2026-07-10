import logging
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.api import health
from app.core.logging import configure_logging

configure_logging()
logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Project Name")

app.include_router(health.router)

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

templates = Jinja2Templates(directory=BASE_DIR / "templates")


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    # Stacktrace/interne Details nur ins Log, nie an den Client (siehe security-engineer-
    # Checkliste: Fehlermeldungen dürfen keine internen Details preisgeben).
    logger.exception("Unbehandelte Ausnahme bei %s %s", request.method, request.url.path)
    return JSONResponse(status_code=500, content={"detail": "Interner Serverfehler"})


@app.get("/")
def index(request: Request):
    return templates.TemplateResponse(request, "index.html", {"title": "Dashboard"})
