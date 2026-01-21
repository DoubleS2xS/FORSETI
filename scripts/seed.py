"""
Seed script - создание тестовых данных для разработки.

Создает 5 тестовых чеков с балансом 1000.00 тенге.

Использование:
    python -m scripts.seed
"""

import asyncio
import random
import string
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker

from app.config import get_settings
from app.models.check import Check, CheckStatus


def generate_check_number() -> str:
    """Генерирует случайный номер чека (8-12 символов)."""
    length = random.randint(8, 12)
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))


async def seed_checks(session: AsyncSession) -> list[Check]:
    """Создает 5 тестовых чеков."""
    
    # Проверяем, есть ли уже данные
    result = await session.execute(select(Check).limit(1))
    if result.scalar_one_or_none():
        print("⚠️  База данных уже содержит данные. Пропускаем seed.")
        return []
    
    test_checks = [
        Check(
            check_number=f"TEST{str(i).zfill(4)}",  # TEST0001, TEST0002, etc.
            balance=Decimal("1000.00"),
            status=CheckStatus.ACTIVE,
        )
        for i in range(1, 6)
    ]
    
    session.add_all(test_checks)
    await session.commit()
    
    # Refresh to get generated IDs
    for check in test_checks:
        await session.refresh(check)
    
    return test_checks


async def main():
    """Основная функция seed скрипта."""
    settings = get_settings()
    
    print("🌱 Запуск seed скрипта...")
    print(f"📦 База данных: {settings.database_url.split('@')[1]}")  # Без пароля
    
    engine = create_async_engine(settings.database_url, echo=False)
    async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    
    async with async_session() as session:
        checks = await seed_checks(session)
        
        if checks:
            print(f"\n✅ Создано {len(checks)} тестовых чеков:\n")
            print(f"{'№':<4} {'Check Number':<14} {'Balance':>12} {'Status':<10}")
            print("-" * 44)
            for i, check in enumerate(checks, 1):
                print(f"{i:<4} {check.check_number:<14} {check.balance:>12.2f} {check.status.value:<10}")
            print()
    
    await engine.dispose()
    print("🎉 Seed завершен!")


if __name__ == "__main__":
    asyncio.run(main())
