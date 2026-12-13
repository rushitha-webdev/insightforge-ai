
from fastapi import FastAPI
from app.api.v1.endpoints import health

app = FastAPI(
    title="InsightForge AI",
    description="Customer Intelligence and Product Decision Platform",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to InsightForge AI!"
    }


# Register health router
app.include_router(health.router)
