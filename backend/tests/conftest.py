# =========================================================
# Pytest
# =========================================================
import pytest


# =========================================================
# SQLAlchemy
# =========================================================
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


# =========================================================
# FastAPI
# =========================================================
from fastapi.testclient import TestClient


# =========================================================
# Application
# =========================================================
from app.main import app


# =========================================================
# Database
# =========================================================
from app.db.database import Base, get_db


# =========================================================
# Models
# =========================================================
from app.models.patient import Patient
from app.models.user import User


# =========================================================
# Authentication dependency
# =========================================================
from app.auth.dependencies import get_current_user


# =========================================================
# SQLite test database
# =========================================================

TEST_DATABASE_URL = "sqlite:///:memory:"


from sqlalchemy.pool import StaticPool


engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={
        "check_same_thread": False
    },
    poolclass=StaticPool
)


TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# =========================================================
# Create test database
# =========================================================
@pytest.fixture
def db_session():

    Base.metadata.create_all(
        bind=engine
    )

    db = TestingSessionLocal()

    try:

        yield db

    finally:

        db.close()

        Base.metadata.drop_all(
            bind=engine
        )


# =========================================================
# Test client
# =========================================================
@pytest.fixture
def client(db_session):

    def override_get_db():

        try:

            yield db_session

        finally:

            pass

    app.dependency_overrides[
        get_db
    ] = override_get_db

    with TestClient(app) as test_client:

        yield test_client

    app.dependency_overrides.clear()


# =========================================================
# Create test patients
# =========================================================
@pytest.fixture
def test_patients(db_session):

    patients = [

        Patient(
            anonymous_id="PAT001",
            infected_status="infected",
            security_level=1
        ),

        Patient(
            anonymous_id="PAT002",
            infected_status="potential",
            security_level=2
        ),

        Patient(
            anonymous_id="PAT003",
            infected_status="infected",
            security_level=3
        ),

        Patient(
            anonymous_id="PAT004",
            infected_status="potential",
            security_level=3
        ),

        Patient(
            anonymous_id="PAT005",
            infected_status="healthy",
            security_level=1
        )
    ]

    db_session.add_all(patients)

    db_session.commit()

    return patients


# =========================================================
# Test users
# =========================================================
@pytest.fixture
def admin_user():

    return User(
        id=1,
        username="test_admin",
        email="admin@test.local",
        hashed_password="fake_hash",
        role="admin",
        is_active=True
    )


@pytest.fixture
def analyst_user():

    return User(
        id=2,
        username="test_analyst",
        email="analyst@test.local",
        hashed_password="fake_hash",
        role="analyst",
        is_active=True
    )


@pytest.fixture
def hospital_user():

    return User(
        id=3,
        username="test_hospital",
        email="hospital@test.local",
        hashed_password="fake_hash",
        role="hospital",
        is_active=True
    )
