from fastapi import FastAPI, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
import uvicorn

from core.models.database import db_helper
from core.models.check import Check
from core.config import settings

app = FastAPI(
    description="Система управления компьютерным клубом",
    version="0.1.0",
)


@app.get("/")
async def root():
    return {"message": "Welcome to FORSETI", "version": "0.1.0"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.get("/api/checks")
async def get_all_checks(db: AsyncSession = Depends(db_helper.session_getter)):
    """Получить все чеки в JSON формате."""
    result = await db.execute(select(Check).order_by(Check.check_number))
    checks = result.scalars().all()
    return {
        "total": len(checks),
        "checks": [
            {
                "id": str(check.id),
                "check_number": check.check_number,
                "balance": float(check.balance),
                "status": check.status.value,
                "created_at": check.created_at.isoformat(),
                "updated_at": check.updated_at.isoformat(),
                "last_login_at": check.last_login_at.isoformat() if check.last_login_at else None,
                "expires_at": check.expires_at.isoformat() if check.expires_at else None,
            }
            for check in checks
        ]
    }


@app.get("/api/checks/{check_number}")
async def get_check_by_number(check_number: str, db: AsyncSession = Depends(db_helper.session_getter)):
    """Получить чек по номеру."""
    result = await db.execute(select(Check).where(Check.check_number == check_number))
    check = result.scalar_one_or_none()

    if not check:
        return {"error": "Check not found", "check_number": check_number}

    return {
        "id": str(check.id),
        "check_number": check.check_number,
        "balance": float(check.balance),
        "status": check.status.value,
        "created_at": check.created_at.isoformat(),
        "updated_at": check.updated_at.isoformat(),
        "last_login_at": check.last_login_at.isoformat() if check.last_login_at else None,
        "expires_at": check.expires_at.isoformat() if check.expires_at else None,
    }


if __name__ == "__main__":
    uvicorn.run(
        "main:main_app",
        reload=True,
        host=settings.run.host,
        port=settings.run.port,
    )