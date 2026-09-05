from fastapi import FastAPI
from app.api.routes.chat_route import router as chat_router
from app.api.routes.auth import router as auth_router
from app.api.routes.conversation_route import router as conversation_router
from app.api.routes.draft_route import router as draft_router

from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins= settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    chat_router,
    prefix="/chat",
    tags=["Chat"],
)

app.include_router(
    auth_router,
    prefix="/auth",
    tags=["auth"]
)

app.include_router(
    conversation_router,
    prefix="/conversation",
    tags=["conversation"]
)

app.include_router(
    draft_router,
    prefix="/draft",
    tags=["draft"],
)