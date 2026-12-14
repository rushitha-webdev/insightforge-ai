from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="Customer Intelligence and Product Decision Platform",
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)


@app.get("/")
def root():
    return {
        "message": f"Welcome to {settings.APP_NAME}!"
    }


app.include_router(
    api_router,
    prefix="/api/v1"
)