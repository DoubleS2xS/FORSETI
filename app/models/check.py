"""
Check model - основная сущность для учета клиентов компьютерного клуба.

Acceptance Criteria:
✅ id: UUID (Primary Key, auto-generated)
✅ check_number: String (уникальный, 8-12 символов, индексированный)
✅ balance: Decimal (точность 2 знака, default=0.00)
✅ status: Enum ['active', 'expired', 'blocked'] (default='active')
✅ created_at: DateTime (auto, indexed)
✅ updated_at: DateTime (auto)
✅ last_login_at: DateTime (nullable)
✅ expires_at: DateTime (nullable, для будущего использования)
"""

import enum
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    Enum,
    Index,
    Numeric,
    String,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class CheckStatus(str, enum.Enum):
    """Статусы чека."""
    ACTIVE = "active"
    EXPIRED = "expired"
    BLOCKED = "blocked"


class Check(Base):
    """
    Модель Check - учетная запись клиента компьютерного клуба.
    
    Attributes:
        id: Уникальный идентификатор (UUID)
        check_number: Номер чека (8-12 символов, уникальный)
        balance: Баланс в тенге (>= 0)
        status: Статус чека (active/expired/blocked)
        created_at: Дата создания
        updated_at: Дата последнего обновления
        last_login_at: Дата последнего входа
        expires_at: Дата истечения срока действия
    """
    
    __tablename__ = "checks"
    
    # Primary Key - UUID auto-generated
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        comment="Уникальный идентификатор чека"
    )
    
    # Check number - unique, 8-12 chars, indexed
    check_number: Mapped[str] = mapped_column(
        String(12),
        unique=True,
        nullable=False,
        index=True,
        comment="Уникальный номер чека (8-12 символов)"
    )
    
    # Balance - Decimal with 2 decimal places, default 0.00, >= 0
    balance: Mapped[Decimal] = mapped_column(
        Numeric(precision=10, scale=2),
        default=Decimal("0.00"),
        nullable=False,
        comment="Баланс в тенге"
    )
    
    # Status - Enum with default 'active'
    status: Mapped[CheckStatus] = mapped_column(
        Enum(CheckStatus, name="check_status", values_callable=lambda x: [e.value for e in x]),
        default=CheckStatus.ACTIVE,
        nullable=False,
        comment="Статус чека"
    )
    
    # Created at - auto timestamp, indexed for queries
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        index=True,
        comment="Дата и время создания"
    )
    
    # Updated at - auto timestamp on update
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
        comment="Дата и время последнего обновления"
    )
    
    # Last login at - nullable
    last_login_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        comment="Дата и время последнего входа"
    )
    
    # Expires at - nullable, for future use
    expires_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        comment="Дата и время истечения срока действия"
    )
    
    # Table constraints
    __table_args__ = (
        # Constraint: balance >= 0
        CheckConstraint("balance >= 0", name="check_balance_non_negative"),
        # Constraint: check_number length 8-12
        CheckConstraint(
            "length(check_number) >= 8 AND length(check_number) <= 12",
            name="check_number_length"
        ),
        # Composite index for common queries (optional optimization)
        Index("ix_checks_status_created", "status", "created_at"),
        {
            "comment": "Таблица чеков клиентов компьютерного клуба"
        }
    )
    
    def __repr__(self) -> str:
        return f"<Check(id={self.id}, number={self.check_number}, balance={self.balance}, status={self.status})>"
    
    def __str__(self) -> str:
        return f"Check #{self.check_number}"
