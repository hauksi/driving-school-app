import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from contextlib import asynccontextmanager

from config import settings
from database import init_db, close_db
from api import questions, road_signs, auth, progress


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await init_db()
    yield
    # Shutdown
    await close_db()


app = FastAPI(
    title=settings.app_name,
    description="API for Icelandic Driving Theory Test App",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(questions.router, prefix=settings.api_prefix)
app.include_router(questions.question_router, prefix=settings.api_prefix)
app.include_router(road_signs.router, prefix=settings.api_prefix)
app.include_router(auth.router, prefix=settings.api_prefix)
app.include_router(auth.admin_router, prefix=settings.api_prefix)
app.include_router(progress.router, prefix=settings.api_prefix)
app.include_router(progress.session_router, prefix=settings.api_prefix)
app.include_router(progress.progress_router, prefix=settings.api_prefix)


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


# ---------------------------------------------------------------------------
# Frontend (single-container deployment)
#
# When STATIC_DIR points at the built React app (the Docker image sets it to
# /app/static), FastAPI serves it too: real files as-is, every other path
# falls back to index.html so client-side routes like /practice work.
# Without STATIC_DIR (local development with `npm run dev`) "/" returns the
# API info as before.
# ---------------------------------------------------------------------------
STATIC_DIR = Path(os.environ.get("STATIC_DIR", "")).resolve() if os.environ.get("STATIC_DIR") else None
_RESERVED = ("api/", "docs", "redoc", "openapi.json", "health")

if STATIC_DIR and (STATIC_DIR / "index.html").is_file():

    def _file_response(path: Path) -> FileResponse:
        # Hashed bundles never change; index.html and the service worker must
        # always be re-checked so new versions are picked up.
        if path.parent.name == "assets":
            headers = {"Cache-Control": "public, max-age=31536000, immutable"}
        elif path.name in ("index.html", "sw.js", "registerSW.js") or path.suffix == ".webmanifest":
            headers = {"Cache-Control": "no-cache"}
        else:
            headers = {"Cache-Control": "public, max-age=3600"}
        return FileResponse(path, headers=headers)

    @app.get("/", include_in_schema=False)
    async def spa_index():
        return _file_response(STATIC_DIR / "index.html")

    @app.get("/{full_path:path}", include_in_schema=False)
    async def spa(full_path: str):
        if full_path.startswith(_RESERVED):
            raise HTTPException(status_code=404)
        candidate = (STATIC_DIR / full_path).resolve()
        if candidate.is_file() and STATIC_DIR in candidate.parents:
            return _file_response(candidate)
        if "." in Path(full_path).name:
            # A missing asset (e.g. an old /assets/*.js) is a real 404, not a page.
            raise HTTPException(status_code=404)
        return _file_response(STATIC_DIR / "index.html")

else:

    @app.get("/")
    async def root():
        return {
            "name": settings.app_name,
            "version": "1.0.0",
            "docs": "/docs",
            "health": "/health"
        }