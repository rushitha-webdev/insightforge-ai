
from fastapi import APIRouter

from app.api.v1.endpoints import health , database

api_router = APIRouter()

# Register endpoint routers
api_router.include_router(health.router)
api_router.include_router(database.router)