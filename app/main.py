from fastapi import FastAPI

from app.api.v1.router import v1_router

app = FastAPI(
    title="Ideas API",
    description="API for managing startup ideas",
    version="0.1.0",
)

app.include_router(v1_router, prefix="/api/v1")


@app.get("/health")
async def health_check():
    return {"status": "ok"}
