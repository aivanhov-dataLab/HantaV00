# =========================================================
# SQLAlchemy session
# =========================================================
from sqlalchemy.orm import Session

# =========================================================
# Models
# =========================================================
from app.models.patient import Patient

# =========================================================
# Schemas
# =========================================================
from app.schemas.patient import (
    PatientCreate,
    PatientUpdate
)

# =========================================================
# Encryption service
# =========================================================
from app.security.encryption import (
    encrypt_data,
    decrypt_data
)


# =========================================================
# Create patient
# =========================================================
def create_patient(
    db: Session,
    patient: PatientCreate
):

    db_patient = Patient(

        anonymous_id=patient.anonymous_id,

        infected_status=patient.infected_status,

        security_level=patient.security_level,

        # ================================================
        # Encrypted medical data
        # ================================================
        real_name=encrypt_data(
            patient.real_name
        ),

        phone_number=encrypt_data(
            patient.phone_number
        ),

        medical_notes=encrypt_data(
            patient.medical_notes
        )
    )

    db.add(db_patient)

    db.commit()

    db.refresh(db_patient)

    # Decrypt before API response
    db_patient.real_name = decrypt_data(
        db_patient.real_name
    )

    db_patient.phone_number = decrypt_data(
        db_patient.phone_number
    )

    db_patient.medical_notes = decrypt_data(
        db_patient.medical_notes
    )

    return db_patient


# =========================================================
# Get all patients
# =========================================================
def get_patients(
    db: Session
):

    patients = db.query(Patient).all()

    # Decrypt sensitive data
    for patient in patients:

        patient.real_name = decrypt_data(
            patient.real_name
        )

        patient.phone_number = decrypt_data(
            patient.phone_number
        )

        patient.medical_notes = decrypt_data(
            patient.medical_notes
        )

    return patients


# =========================================================
# Get patient by ID
# =========================================================
def get_patient_by_id(
    db: Session,
    patient_id: int
):

    patient = (
        db.query(Patient)
        .filter(Patient.id == patient_id)
        .first()
    )

    if patient:

        patient.real_name = decrypt_data(
            patient.real_name
        )

        patient.phone_number = decrypt_data(
            patient.phone_number
        )

        patient.medical_notes = decrypt_data(
            patient.medical_notes
        )

    return patient


# =========================================================
# Update patient
# =========================================================
def update_patient(
    db: Session,
    patient_id: int,
    updated_data: PatientUpdate
):

    patient = (
        db.query(Patient)
        .filter(Patient.id == patient_id)
        .first()
    )

    if not patient:
        return None

    patient.infected_status = (
        updated_data.infected_status
    )

    patient.security_level = (
        updated_data.security_level
    )

    # Encrypt sensitive data
    patient.real_name = encrypt_data(
        updated_data.real_name
    )

    patient.phone_number = encrypt_data(
        updated_data.phone_number
    )

    patient.medical_notes = encrypt_data(
        updated_data.medical_notes
    )

    db.commit()

    db.refresh(patient)

    # Decrypt before response
    patient.real_name = decrypt_data(
        patient.real_name
    )

    patient.phone_number = decrypt_data(
        patient.phone_number
    )

    patient.medical_notes = decrypt_data(
        patient.medical_notes
    )

    return patient


# =========================================================
# Delete patient
# =========================================================
def delete_patient(
    db: Session,
    patient_id: int
):

    patient = (
        db.query(Patient)
        .filter(Patient.id == patient_id)
        .first()
    )

    if not patient:
        return None

    db.delete(patient)

    db.commit()

    return patient