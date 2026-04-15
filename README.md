# Campus Placement Analytics System

Campus Placement Analytics System is a full-stack analytics platform for managing and analyzing college placement activity. It combines operational workflows such as student profile management, job posting, applications, and offer tracking with analytics dashboards and machine learning predictions for placement probability, salary estimation, and skill-gap analysis.

This repository currently focuses on product and technical documentation derived from the project PRD. The documentation is written so it can support three use cases:

- Project planning and execution
- Team onboarding and implementation guidance
- Interview preparation and project explanation

## Problem Statement

Traditional campus placement processes are often fragmented across spreadsheets, emails, and disconnected portals. This makes it difficult to:

- Track placement progress centrally
- Analyze department/company-wise trends
- Predict student readiness and placement chances
- Generate reports for placement teams and administrators
- Give students personalized guidance based on data

This system addresses those gaps through a centralized web platform with operational, analytical, and predictive capabilities.

## Core Goals

- Centralize placement data in a single platform
- Provide dashboards for placement officers, admins, students, and companies
- Offer data-driven decision support using analytics and ML
- Improve placement preparation through insights and recommendations
- Enable reporting, export, and future scalability

## User Roles

### Student
- View and manage profile, academics, skills, projects, certifications, and resume
- Track applications and placement status
- View placement probability and salary predictions
- Get recommendations and skill-gap insights

### Placement Officer
- Manage student placement data
- Manage companies, jobs, applications, and placement results
- Access dashboards, trends, and reports
- Review profiles and drive placement strategy

### Admin
- Manage users, permissions, and platform configuration
- Access complete system analytics
- Audit operations and oversee governance

### Company Representative
- Post job requirements
- View relevant aggregated student data
- Participate in the hiring workflow

## Proposed Tech Stack

### Frontend
- React.js
- Redux
- Material UI
- Chart.js or D3.js

### Backend
- Flask with Python
- Alternative option: Spring Boot with Java

### Database
- MySQL

### Analytics and ML
- Pandas
- NumPy
- Scikit-learn
- Optional XGBoost

### DevOps and Deployment
- Docker
- AWS or Azure
- Redis for caching
- Celery or cron for scheduled processing

## Functional Modules

1. Student Profile Management
2. Placement Data Management
3. Analytics Dashboard
4. ML Prediction Engine
5. Reporting and Notifications

## System Highlights

- JWT-based authentication with RBAC
- Modular API-driven architecture
- Real-time and historical analytics
- Prediction APIs for placement and salary outcomes
- Extensible reporting and export workflows
- Deployment-ready with Docker and cloud support

## Documentation Map

- [Project Overview](d:\SDE_3\docs\project-overview.md)
- [System Architecture](d:\SDE_3\docs\architecture.md)
- [Authentication and Authorization](d:\SDE_3\docs\authentication.md)
- [API Documentation](d:\SDE_3\docs\api.md)
- [Database Design](d:\SDE_3\docs\database.md)
- [Analytics and ML Pipeline](d:\SDE_3\docs\ml-analytics.md)
- [Data Flow and Processing](d:\SDE_3\docs\dataflow.md)
- [Implementation Roadmap](d:\SDE_3\docs\roadmap.md)
- [Interview Guide](d:\SDE_3\docs\interview-guide.md)

## Recommended Folder Layout

```text
campus-placement-analytics/
|-- frontend/
|-- backend/
|-- docs/
|-- docker/
|-- scripts/
\-- README.md
```

## Suggested Development Flow

1. Set up repository, environments, linting, formatting, and Docker.
2. Implement database schema and migrations.
3. Build authentication and RBAC.
4. Implement student, company, job, and application workflows.
5. Add analytics APIs and dashboards.
6. Build ML pipeline and prediction endpoints.
7. Add reporting, notification, and export features.
8. Complete testing, optimization, deployment, and documentation.

## Non-Functional Targets

- Page load time under 2 seconds
- API response time under 500 ms
- ML response time under 3 seconds
- Support for 1000+ concurrent users
- Test coverage above 80 percent
- System uptime target of 99.5 percent

## Security Overview

- JWT authentication
- Role-based access control
- Password hashing with bcrypt
- HTTPS for data in transit
- Encryption for sensitive stored data
- Audit logging and monitoring

## Why This Project Is Strong for Interviews

This project demonstrates:

- Full-stack design thinking
- Database modeling and transactional workflows
- API design and RBAC
- Analytics dashboard design
- Applied machine learning in a product context
- Scalability, caching, testing, and deployment planning

## Status

This repository currently contains detailed project documentation and implementation guidance. The actual application code can be developed phase by phase using the roadmap and technical design in the `docs/` directory.

## Current Build Status

The repository now includes an initial working scaffold for:

- Flask backend with app factory and SQLite persistence
- JWT authentication and role-aware route protection
- Core models for users, students, companies, jobs, and applications
- Seeded demo accounts and starter placement data
- React frontend with login, dashboard, students, and jobs pages
- Basic Docker Compose setup for local development

## Backend Features Implemented

- `GET /api/health`
- `POST /api/auth/register`
- `POST /api/auth/login`
- `POST /api/auth/logout`
- `POST /api/auth/refresh-token`
- `GET /api/students`
- `GET /api/students/{id}`
- `POST /api/students`
- `PUT /api/students/{id}`
- `GET /api/companies`
- `POST /api/companies`
- `GET /api/jobs`
- `GET /api/jobs/{id}`
- `POST /api/jobs`
- `PUT /api/jobs/{id}/status`
- `POST /api/applications`
- `GET /api/applications/student/{student_id}`
- `GET /api/applications/job/{job_id}`
- `PUT /api/applications/{id}/status`
- `GET /api/analytics/dashboard`

## Seeded Demo Accounts

These accounts are created automatically on first backend startup:

- Admin: `admin@campus.local` / `Admin@123`
- Placement Officer: `officer@campus.local` / `Officer@123`
- Student: `student@campus.local` / `Student@123`

## Run Locally

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python run.py
```

### Frontend

```bash
cd frontend
npm install
copy .env.example .env
npm run dev
```

The backend runs on `http://127.0.0.1:5000` and the frontend runs on `http://127.0.0.1:5173`.

## Next Recommended Build Steps

1. Add Marshmallow or Pydantic validation schemas.
2. Add placement results, predictions, and reporting modules.
3. Move seed logic into dedicated scripts and add migrations.
4. Add Redux or a more structured frontend state layer.
5. Add tests for auth and application workflows.
