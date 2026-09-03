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
# Test total patients
# =========================================================
def test_get_total_patients(
    db_session,
    test_patients
):

    result = get_total_patients(
        db_session
    )

    assert result == {
        "total_patients": 5
    }


# =========================================================
# Test critical cases
# =========================================================
def test_get_critical_cases(
    db_session,
    test_patients
):

    result = get_critical_cases(
        db_session
    )

    assert result == {
        "critical_cases": 2
    }


# =========================================================
# Test security levels
# =========================================================
def test_get_security_statistics(
    db_session,
    test_patients
):

    result = get_security_statistics(
        db_session
    )

    assert result == {

        "level_1": 2,

        "level_2": 1,

        "level_3": 2
    }


# =========================================================
# Test global statistics
# =========================================================
def test_get_global_statistics(
    db_session,
    test_patients
):

    result = get_global_statistics(
        db_session
    )

    assert result == {

        "total_patients": 5,

        "infected": 2,

        "potential_cases": 2,

        "critical_cases": 2
    }
