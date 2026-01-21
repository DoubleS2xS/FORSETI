"""
Tests for Check model.
"""
import uuid
from decimal import Decimal
from datetime import datetime

import pytest

from app.models.check import Check, CheckStatus


class TestCheckModel:
    """Tests for Check model definition."""
    
    def test_check_status_enum_values(self):
        """Test that CheckStatus has correct values."""
        assert CheckStatus.ACTIVE.value == "active"
        assert CheckStatus.EXPIRED.value == "expired"
        assert CheckStatus.BLOCKED.value == "blocked"
    
    def test_check_model_has_required_columns(self):
        """Test that Check model has all required columns."""
        columns = Check.__table__.columns
        
        assert "id" in columns
        assert "check_number" in columns
        assert "balance" in columns
        assert "status" in columns
        assert "created_at" in columns
        assert "updated_at" in columns
        assert "last_login_at" in columns
        assert "expires_at" in columns
    
    def test_check_number_is_unique(self):
        """Test that check_number column has unique constraint."""
        check_number_col = Check.__table__.columns["check_number"]
        assert check_number_col.unique is True
    
    def test_check_number_is_indexed(self):
        """Test that check_number column is indexed."""
        check_number_col = Check.__table__.columns["check_number"]
        assert check_number_col.index is True
    
    def test_check_number_is_not_nullable(self):
        """Test that check_number cannot be NULL."""
        check_number_col = Check.__table__.columns["check_number"]
        assert check_number_col.nullable is False
    
    def test_balance_has_correct_precision(self):
        """Test that balance has Decimal with 2 decimal places."""
        balance_col = Check.__table__.columns["balance"]
        assert balance_col.type.precision == 10
        assert balance_col.type.scale == 2
    
    def test_created_at_is_indexed(self):
        """Test that created_at column is indexed."""
        created_at_col = Check.__table__.columns["created_at"]
        assert created_at_col.index is True
    
    def test_check_table_has_constraints(self):
        """Test that table has required check constraints."""
        constraints = {c.name for c in Check.__table__.constraints}
        assert "check_balance_non_negative" in constraints
        assert "check_number_length" in constraints
    
    def test_check_repr(self):
        """Test Check __repr__ method."""
        check = Check(
            id=uuid.uuid4(),
            check_number="ABC12345",
            balance=Decimal("100.00"),
            status=CheckStatus.ACTIVE,
        )
        repr_str = repr(check)
        assert "ABC12345" in repr_str
        assert "100.00" in repr_str
    
    def test_check_str(self):
        """Test Check __str__ method."""
        check = Check(check_number="ABC12345")
        assert str(check) == "Check #ABC12345"
