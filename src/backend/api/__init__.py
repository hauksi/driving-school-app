from .questions import router, question_router
from .road_signs import router as road_signs_router
from .auth import router as auth_router, admin_router
from .progress import router as attempts_router, session_router, progress_router

__all__ = [
    "router",
    "question_router",
    "road_signs_router",
    "auth_router",
    "admin_router",
    "attempts_router",
    "session_router",
    "progress_router",
]