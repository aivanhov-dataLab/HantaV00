# =========================================================
# SQLAlchemy
# =========================================================
from sqlalchemy.orm import Session

from sqlalchemy import func

# =========================================================
# Patient model
# =========================================================
from app.models.patient import Patient


# =========================================================
# Total patients
# =========================================================
def get_total_patients(
    db: Session
):

    total = db.query(
        func.count(Patient.id)
    ).scalar()

    return {
        "total_patients": total
    }


# =========================================================
# Critical cases
# =========================================================
def get_critical_cases(
    db: Session
):

    critical = (
        db.query(Patient)
        .filter(
            Patient.security_level == 3
        )
        .count()
    )

    return {
        "critical_cases": critical
    }


# =========================================================
# Security levels statistics
# =========================================================
def get_security_statistics(
    db: Session
):

    level_1 = (
        db.query(Patient)
        .filter(
            Patient.security_level == 1
        )
        .count()
    )

    level_2 = (
        db.query(Patient)
        .filter(
            Patient.security_level == 2
        )
        .count()
    )

    level_3 = (
        db.query(Patient)
        .filter(
            Patient.security_level == 3
        )
        .count()
    )

    return {

        "level_1": level_1,

        "level_2": level_2,

        "level_3": level_3
    }


# =========================================================
# Global epidemic statistics
# =========================================================
def get_global_statistics(
    db: Session
):

    total_patients = (
        db.query(Patient)
        .count()
    )

    infected = (
        db.query(Patient)
        .filter(
            Patient.infected_status == "infected"
        )
        .count()
    )

    potential_cases = (
        db.query(Patient)
        .filter(
            Patient.infected_status == "potential"
        )
        .count()
    )

    critical_cases = (
        db.query(Patient)
        .filter(
            Patient.security_level == 3
        )
        .count()
    )

    return {

        "total_patients": total_patients,

        "infected": infected,

        "potential_cases": potential_cases,

        "critical_cases": critical_cases
    }