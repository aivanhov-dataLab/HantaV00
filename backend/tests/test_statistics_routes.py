# =========================================================
# Authentication dependency
# =========================================================
from app.auth.dependencies import (
    get_current_user
)


# =========================================================
# FastAPI application
# =========================================================
from app.main import app


# =========================================================
# Test authentication
# =========================================================
def test_statistics_without_authentication(
    client,
    test_patients
):

    response = client.get(
        "/statistics/total-patients"
    )

    assert response.status_code == 401


# =========================================================
# Test admin access
# =========================================================
def test_statistics_admin_access(
    client,
    test_patients,
    admin_user
):

    app.dependency_overrides[
        get_current_user
    ] = lambda: admin_user

    response = client.get(
        "/statistics/global"
    )

    assert response.status_code == 200

    assert response.json() == {

        "total_patients": 5,

        "infected": 2,

        "potential_cases": 2,

        "critical_cases": 2
    }

    app.dependency_overrides.clear()


# =========================================================
# Test analyst access
# =========================================================
def test_statistics_analyst_access(
    client,
    test_patients,
    analyst_user
):

    app.dependency_overrides[
        get_current_user
    ] = lambda: analyst_user

    response = client.get(
        "/statistics/global"
    )

    assert response.status_code == 200

    assert response.json() == {

        "total_patients": 5,

        "infected": 2,

        "potential_cases": 2,

        "critical_cases": 2
    }

    app.dependency_overrides.clear()


# =========================================================
# Test unauthorized role
# =========================================================
def test_statistics_hospital_access_forbidden(
    client,
    test_patients,
    hospital_user
):

    app.dependency_overrides[
        get_current_user
    ] = lambda: hospital_user

    response = client.get(
        "/statistics/global"
    )

    assert response.status_code == 403

    app.dependency_overrides.clear()


# =========================================================
# Test all statistics endpoints
# =========================================================
def test_all_statistics_endpoints(
    client,
    test_patients,
    admin_user
):

    app.dependency_overrides[
        get_current_user
    ] = lambda: admin_user

    endpoints = [

        "/statistics/total-patients",

        "/statistics/critical-cases",

        "/statistics/security-levels",

        "/statistics/global"
    ]

    for endpoint in endpoints:

        response = client.get(endpoint)

        assert response.status_code == 200

    app.dependency_overrides.clear()
