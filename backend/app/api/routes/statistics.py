# =========================================================
# FastAPI
# =========================================================
from fastapi import (
    APIRouter,
    Depends
)

# =========================================================
# SQLAlchemy session
# =========================================================
from sqlalchemy.orm import Session

# =========================================================
# Database session
# =========================================================
from app.db.database import get_db

# =========================================================
# Statistics services
# =========================================================
from app.services.statistics_service import (

    get_total_patients,

    get_critical_cases,

    get_security_statistics,

    get_global_statistics
)

# =========================================================
# Authentication
# =========================================================
from app.auth.dependencies import (
    get_current_user
)

# =========================================================
# Permissions
# =========================================================
from app.auth.permissions import (
    require_admin_or_analyst
)


# =========================================================
# Router configuration
# =========================================================
router = APIRouter(

    prefix="/statistics",

    tags=["Statistics"]
)


# =========================================================
# Total patients statistics
# =========================================================
@router.get(
    "/total-patients"
)
def total_patients_statistics(

    db: Session = Depends(get_db),

    current_user=Depends(
        require_admin_or_analyst
    )
):

    return get_total_patients(db)


# =========================================================
# Critical cases statistics
# =========================================================
@router.get(
    "/critical-cases"
)
def critical_cases_statistics(

    db: Session = Depends(get_db),

    current_user=Depends(
        require_admin_or_analyst
    )
):

    return get_critical_cases(db)


# =========================================================
# Security levels statistics
# =========================================================
@router.get(
    "/security-levels"
)
def security_levels_statistics(

    db: Session = Depends(get_db),

    current_user=Depends(
        require_admin_or_analyst
    )
):

    return get_security_statistics(db)


# =========================================================
# Global epidemic statistics
# =========================================================
@router.get(
    "/global"
)
def global_statistics(

    db: Session = Depends(get_db),

    current_user=Depends(
        require_admin_or_analyst
    )
):

    return get_global_statistics(db)