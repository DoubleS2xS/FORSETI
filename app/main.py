from fastapi import FastAPI

from app.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description="Система управления компьютерным клубом",
    version="0.1.0",
)


@app.get("/")
async def root():
    return {"message": "Welcome to FORSETI", "version": "0.1.0"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
