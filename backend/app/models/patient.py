# =========================================================
# SQLAlchemy imports
# =========================================================
from sqlalchemy import (
    Column,
    Integer,
    String
)

# =========================================================
# Database base
# =========================================================
from app.db.database import Base


# =========================================================
# Patient model
# =========================================================
class Patient(Base):

    __tablename__ = "patients"

    # Primary ID
    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    # Anonymous patient ID
    anonymous_id = Column(
        String,
        unique=True,
        index=True
    )

    # Patient status
    infected_status = Column(String)

    # Security level
    # 1 = low
    # 2 = medium
    # 3 = critical
    security_level = Column(Integer)

    # =====================================================
    # Sensitive encrypted medical data
    # =====================================================

    # Real patient name
    real_name = Column(String)

    # Patient phone number
    phone_number = Column(String)

    # Confidential medical notes
    medical_notes = Column(String)