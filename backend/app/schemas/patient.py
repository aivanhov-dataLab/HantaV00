# =========================================================
# Pydantic
# =========================================================
from pydantic import (
    BaseModel,
    Field
)


# =========================================================
# Patient creation schema
# =========================================================
class PatientCreate(BaseModel):

    # Anonymous identifier
    anonymous_id: str

    # Infection status
    infected_status: str

    # Security level
    security_level: int = Field(
        ge=1,
        le=3
    )

    # =====================================================
    # Sensitive data
    # =====================================================

    real_name: str

    phone_number: str

    medical_notes: str


# =========================================================
# Patient update schema
# =========================================================
class PatientUpdate(BaseModel):

    infected_status: str

    security_level: int = Field(
        ge=1,
        le=3
    )

    real_name: str

    phone_number: str

    medical_notes: str


# =========================================================
# Patient response schema
# =========================================================
class PatientResponse(BaseModel):

    id: int

    anonymous_id: str

    infected_status: str

    security_level: int

    # Sensitive data
    real_name: str

    phone_number: str

    medical_notes: str

    class Config:

        from_attributes = True