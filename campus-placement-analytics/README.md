# Campus Placement Analytics Platform

A comprehensive, full-stack microservices application designed to digitize, manage, and analyze campus placement activities. Built with modern web technologies and featuring AI-powered placement insights.

## 🚀 Features

- **Role-Based Dashboards**: Distinct interfaces for Students, Placement Officers, and Companies.
- **Job & Application Management**: Browse jobs, apply with one click, and track application statuses.
- **Automated Notifications**: Real-time alerts when application statuses change.
- **Analytics Engine**: Visual representations of placement trends, top companies, and department-wise statistics using Chart.js.
- **AI Placement Insights**: An integrated Machine Learning service that predicts a student's placement probability and expected salary range based on their academic metrics.
- **Containerized Architecture**: Fully orchestrated with Docker and Docker Compose for seamless development and production deployment.

## 🛠️ Technology Stack

- **Frontend**: React (Vite), TypeScript, Material-UI (MUI), Redux Toolkit, Chart.js
- **Backend**: Python, Flask, SQLAlchemy (ORM), Flask-JWT-Extended (Auth)
- **Database**: MySQL 8.0
- **Machine Learning**: Python, scikit-learn, Pandas, Flask
- **DevOps**: Docker, Docker Compose, Nginx

## 🏗️ Getting Started

### Prerequisites
- Docker and Docker Desktop (if on Windows/Mac) installed and running.

### 1. Clone & Start
Run the following commands to spin up the entire application:

```bash
git clone https://github.com/Adityapandey6969/campus-placement-analytics.git
cd campus-placement-analytics
docker compose up --build
```

### 2. Access the Application
Once the containers are running, access the platform at:
- **Frontend URL**: `http://localhost:3000`

### 3. Generate Mock Data (Optional)
To populate the database with realistic mock data (jobs, companies, students) for testing:
Open a second terminal and run:
```bash
docker exec campus-placement-analytics-backend-1 python seed.py
```

### 4. Demo Accounts
After seeding the data, you can use these mock accounts to test the system:
| Role | Email | Password |
|------|-------|----------|
| Admin | admin@campus.local | Admin@123 |
| Officer | officer@campus.local | Officer@123 |
| Student | student@campus.local | Student@123 |

## 📖 Deployment

For detailed production deployment instructions, including SSL configuration and cloud setup, refer to the [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) guide.

## 🧪 Testing

The backend includes a comprehensive `pytest` test suite covering authentication flows and core database models.
```bash
# Run tests inside the backend container
docker exec campus-placement-analytics-backend-1 pytest
```
