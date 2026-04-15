# System Architecture

## Architecture Style

The recommended architecture is a modular three-tier system:

1. Presentation layer: React frontend
2. Application layer: Flask backend APIs and services
3. Data layer: MySQL, Redis, and model artifacts

This design separates UI logic, business logic, and persistence logic, which improves maintainability, testability, and scalability.

## Logical Components

### Frontend

Responsibilities:

- Render dashboards and forms
- Manage client-side routing
- Handle authentication state
- Integrate charts and visualizations
- Call backend APIs through service modules

Recommended modules:

- Auth module
- Student module
- Jobs module
- Applications module
- Dashboard module
- Reporting module
- Admin module

### Backend API

Responsibilities:

- Expose REST endpoints
- Enforce authorization and validation
- Execute business workflows
- Coordinate DB, cache, and ML services
- Generate exports and reports

Recommended backend layers:

- Controllers or routes
- Schemas or validators
- Services
- Repositories or data access
- Models
- ML service layer
- Utility and config modules

### Database Layer

Responsibilities:

- Persist users, students, companies, jobs, applications, skills, and predictions
- Support transactional updates and reporting queries
- Provide indexed access for analytical APIs

### Cache Layer

Redis is recommended for:

- Dashboard aggregations
- Repeated analytics results
- Session-related metadata if needed
- Throttling or rate-limit helpers

### ML Layer

Responsibilities:

- Data preprocessing
- Feature engineering
- Model training
- Model persistence
- Online inference via API

## Request Lifecycle

1. User accesses frontend UI.
2. Frontend sends request to API with JWT.
3. Backend validates token and role.
4. Service layer executes business logic.
5. Data is fetched from MySQL or Redis.
6. Response is returned to frontend.
7. Frontend updates UI or charts.

For ML requests:

1. Frontend submits prediction request.
2. Backend validates payload.
3. ML service converts input into feature vector.
4. Trained model performs inference.
5. Prediction is logged to the database.
6. Response includes score, range, and influencing factors.

## Recommended Deployment Topology

- Frontend as static SPA on Netlify, Vercel, or S3 + CDN
- Backend as containerized API on AWS ECS, EC2, Azure App Service, or similar
- MySQL on managed database or VM
- Redis as managed cache or container
- Object storage for resumes and exports
- Email service for notifications
- Monitoring and logging stack

## Scalability Strategy

- Stateless backend instances for horizontal scaling
- Redis caching for expensive reads
- Database indexing for filters and joins
- Background jobs for report generation and scheduled tasks
- CDN for frontend assets

## Security Architecture

- JWT access token and refresh token model
- RBAC middleware
- Strong password hashing
- HTTPS-only production traffic
- Input validation at API boundary
- Audit trails for critical actions

## Why This Architecture Works

- Simple enough for a single-developer project
- Structured enough for future team scaling
- Supports both transactional and analytical workloads
- Makes ML integration practical without overcomplicating the stack
