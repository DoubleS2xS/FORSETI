"""Create checks table

Revision ID: 001
Revises: 
Create Date: 2026-01-21

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = '001'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Create enum type for check status
    check_status_enum = postgresql.ENUM(
        'active', 'expired', 'blocked',
        name='check_status',
        create_type=True
    )
    check_status_enum.create(op.get_bind(), checkfirst=True)
    
    # Create checks table
    op.create_table(
        'checks',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True, 
                  server_default=sa.text('gen_random_uuid()'),
                  comment='Уникальный идентификатор чека'),
        sa.Column('check_number', sa.String(12), nullable=False,
                  comment='Уникальный номер чека (8-12 символов)'),
        sa.Column('balance', sa.Numeric(precision=10, scale=2), nullable=False,
                  server_default='0.00',
                  comment='Баланс в тенге'),
        sa.Column('status', check_status_enum, nullable=False,
                  server_default='active',
                  comment='Статус чека'),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False,
                  server_default=sa.func.now(),
                  comment='Дата и время создания'),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=False,
                  server_default=sa.func.now(),
                  comment='Дата и время последнего обновления'),
        sa.Column('last_login_at', sa.DateTime(timezone=True), nullable=True,
                  comment='Дата и время последнего входа'),
        sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True,
                  comment='Дата и время истечения срока действия'),
        comment='Таблица чеков клиентов компьютерного клуба'
    )
    
    # Create indexes
    op.create_index('ix_checks_check_number', 'checks', ['check_number'], unique=True)
    op.create_index('ix_checks_created_at', 'checks', ['created_at'])
    op.create_index('ix_checks_status_created', 'checks', ['status', 'created_at'])
    
    # Create constraints
    op.create_check_constraint(
        'check_balance_non_negative',
        'checks',
        'balance >= 0'
    )
    op.create_check_constraint(
        'check_number_length',
        'checks',
        'length(check_number) >= 8 AND length(check_number) <= 12'
    )


def downgrade() -> None:
    # Drop constraints
    op.drop_constraint('check_number_length', 'checks', type_='check')
    op.drop_constraint('check_balance_non_negative', 'checks', type_='check')
    
    # Drop indexes
    op.drop_index('ix_checks_status_created', 'checks')
    op.drop_index('ix_checks_created_at', 'checks')
    op.drop_index('ix_checks_check_number', 'checks')
    
    # Drop table
    op.drop_table('checks')
    
    # Drop enum type
    check_status_enum = postgresql.ENUM('active', 'expired', 'blocked', name='check_status')
    check_status_enum.drop(op.get_bind(), checkfirst=True)
