# HantaV00

## Secure Epidemic Monitoring & Medical Data Management Platform

HantaV00 is a secure full-stack epidemic monitoring platform designed for hospitals and healthcare institutions.

The platform helps medical organizations:

* manage infected and potentially infected patients,
* centralize epidemiological data,
* monitor outbreaks in real time,
* secure sensitive medical information,
* and generate advanced epidemic statistics.

The project is built with a strong focus on:

* cybersecurity,
* backend engineering,
* DevOps practices,
* scalable infrastructure,
* and future AI integration.

---

# Project Vision

HantaV00 aims to become a modern healthcare monitoring platform capable of supporting:

* hospitals,
* clinics,
* emergency response teams,
* and public health authorities.

The platform is designed around:

* secure medical data handling,
* scalable backend architecture,
* full-stack web technologies,
* infrastructure automation,
* and future AI-assisted analytics.

---

# Main Objectives

* Centralized patient management
* Epidemic surveillance
* Anonymous patient tracking
* Secure medical data encryption
* Real-time epidemic statistics
* Multi-user hospital access
* Role-based authorization
* Scalable deployment infrastructure

---

# Technologies Used

## Backend

* Python
* FastAPI
* SQLAlchemy
* Pydantic

## Database

* PostgreSQL

## Security

* JWT Authentication
* bcrypt Password Hashing
* Fernet Encryption

## DevOps & Infrastructure

* Docker
* Docker Compose
* Git
* GitHub

## Planned Frontend Stack

* React
* TypeScript
* Tailwind CSS
* Axios
* Chart libraries

## Future Infrastructure

* Ansible
* CI/CD Pipelines
* Monitoring & Logging
* AI Integration

---

# Full Project Architecture

```bash id="u7m2qx"
HantaV00/
│
├── backend/                  # FastAPI backend
│   ├── app/
│   │   ├── api/
│   │   ├── auth/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── security/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/                 # Future React frontend
│
├── ansible/                  # Future deployment automation
│
├── infrastructure/           # Future infrastructure configs
│
├── docker-compose.yml
│
├── .env
│
└── README.md
```

---

# Security Features

## Authentication

* JWT secure authentication
* Token-based session management
* Password hashing with bcrypt

---

## Authorization

Role-Based Access Control (RBAC):

| Role          | Permissions                 |
| ------------- | --------------------------- |
| admin         | Full access                 |
| analyst       | Statistics and read access  |
| medical_staff | Patient management          |
| super_admin   | Full infrastructure control |

---

## Medical Data Protection

Sensitive patient information is encrypted before storage.

Encrypted fields:

* Real patient name
* Phone number
* Medical notes

---

# Epidemiological Features

The platform is designed to:

* monitor epidemic progression,
* identify critical patients,
* classify patients by risk level,
* generate medical statistics,
* and provide real-time monitoring dashboards.

---

# Security Levels

| Level | Description   |
| ----- | ------------- |
| 1     | Low Risk      |
| 2     | Medium Risk   |
| 3     | Critical Risk |

---

# API Documentation

Swagger documentation:

```bash id="p4m8qv"
http://127.0.0.1:8000/docs
```

---

# Run the Project

## Clone Repository

```bash id="t1m7qx"
git clone https://github.com/aivanhov-dataLab/HantaV00.git
```

---

## Backend Setup

```bash id="v8q2mx"
cd HantaV00/backend

python -m venv venv
```

---

## Activate Virtual Environment

### Windows Git Bash

```bash id="k5m8qp"
source venv/Scripts/activate
```

---

## Install Dependencies

```bash id="r2q7mv"
pip install -r requirements.txt
```

---

## Start PostgreSQL

```bash id="x9m1qv"
docker compose up -d
```

---

## Start FastAPI

```bash id="m4x8qp"
uvicorn app.main:app --reload
```

---

# Development Roadmap

## Phase 1 — Project Foundation

* [x] Create GitHub repository
* [x] Configure local Git project
* [x] Configure VS Code environment
* [x] Create backend architecture
* [x] Configure virtual environment
* [x] Initialize FastAPI application
* [x] Configure PostgreSQL
* [x] Configure Docker
* [x] Configure Docker Compose
* [x] Create SQLAlchemy database connection

---

## Phase 2 — Patient Management System

* [x] Create Patient model
* [x] Create Pydantic schemas
* [x] Create CRUD services
* [x] Create patient API routes
* [x] Validate security levels
* [x] Test CRUD endpoints
* [x] Implement anonymous patient IDs

---

## Phase 3 — Authentication & Security

* [x] JWT authentication
* [x] Password hashing with bcrypt
* [x] User registration
* [x] User login
* [x] Protected API routes
* [x] User roles system
* [x] RBAC authorization
* [x] Admin permissions
* [x] Analyst permissions
* [x] Current user authentication

---

## Phase 4 — Medical Data Encryption

* [x] Configure encryption system
* [x] Implement Fernet encryption
* [x] Encrypt patient sensitive data
* [x] Decrypt API responses
* [x] Protect medical notes
* [x] Protect phone numbers
* [x] Secure database storage
* [x] Test encrypted PostgreSQL storage

---

## Phase 5 — Epidemiological Statistics

* [ ] Global patient statistics
* [ ] Critical cases statistics
* [ ] Risk-level analytics
* [ ] Hospital monitoring dashboard
* [ ] Epidemic evolution tracking
* [ ] Statistical API endpoints
* [ ] Reporting system

---

## Phase 6 — Frontend Application

* [ ] Initialize React frontend
* [ ] Configure TypeScript
* [ ] Create authentication pages
* [ ] Create medical dashboard
* [ ] Create patient management UI
* [ ] Integrate backend API
* [ ] Add charts and analytics
* [ ] Responsive design

---

## Phase 7 — DevOps & Infrastructure

* [ ] Configure Ansible
* [ ] Automate deployment
* [ ] Configure CI/CD pipelines
* [ ] Production Docker setup
* [ ] Configure Nginx
* [ ] Monitoring and logging
* [ ] Infrastructure hardening

---

## Phase 8 — Advanced Security

* [ ] Audit logging
* [ ] API rate limiting
* [ ] HTTPS configuration
* [ ] Secrets management
* [ ] Advanced RBAC
* [ ] Security monitoring

---

## Phase 9 — AI Integration (Future)

* [ ] AI epidemic prediction
* [ ] AI anomaly detection
* [ ] AI-assisted analytics
* [ ] Configurable AI module
* [ ] AI monitoring services

---

# Educational Objectives

This project is also a professional learning journey covering:

* Backend Engineering
* API Development
* Git Workflow
* Docker & Containers
* PostgreSQL
* Cybersecurity
* Encryption
* RBAC Systems
* DevOps Practices
* Infrastructure Automation
* Full-Stack Development

---

# Current Status

HantaV00 is currently under active development.

The backend security architecture is operational and includes:

* secure authentication,
* encrypted medical data,
* RBAC authorization,
* and Dockerized PostgreSQL infrastructure.

---

# Author

Project developed by Aivanhov NGUETSE as part of an advanced backend engineering and DevOps learning initiative.

---

# Disclaimer

This project is currently intended for educational, research, and prototype purposes.
