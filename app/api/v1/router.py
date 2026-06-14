from fastapi import APIRouter

from app.api.v1.endpoints import ideas

v1_router = APIRouter()

v1_router.include_router(ideas.router)
