# API Documentation

## API Design Principles

- REST-style resource-oriented endpoints
- JSON request and response format
- JWT-protected private APIs
- Consistent status codes and error responses
- Pagination, filtering, and sorting for list endpoints

## Base Path

```text
/api
```

## Common Response Pattern

### Success

```json
{
  "success": true,
  "message": "Operation completed successfully",
  "data": {}
}
```

### Error

```json
{
  "success": false,
  "message": "Validation failed",
  "errors": {
    "field": "Error description"
  }
}
```

## Authentication APIs

### `POST /api/auth/register`

Purpose:
- Create a new user account

Typical request fields:
- email
- password
- role
- profile metadata

Response:
- user summary
- access token
- refresh token

### `POST /api/auth/login`

Purpose:
- Authenticate existing user

Response:
- access token
- refresh token
- user profile summary

### `POST /api/auth/logout`

Purpose:
- End current session and revoke refresh token if token persistence is used

### `POST /api/auth/refresh-token`

Purpose:
- Issue a new access token

### `POST /api/auth/forgot-password`

Purpose:
- Initiate password reset workflow

## Student APIs

### `GET /api/students`

Purpose:
- List students for admin or placement officer use

Supports:
- pagination
- search
- department filter
- batch filter

### `GET /api/students/{id}`

Purpose:
- Fetch student record by ID

### `POST /api/students`

Purpose:
- Create student profile

### `PUT /api/students/{id}`

Purpose:
- Update student profile

### `DELETE /api/students/{id}`

Purpose:
- Soft delete or deactivate student record

### `GET /api/students/{id}/profile`

Purpose:
- Return extended profile with academics, skills, and placement details

### `PUT /api/students/{id}/skills`

Purpose:
- Add or update student skills

## Company and Job APIs

### `GET /api/companies`

Purpose:
- Return company list

### `POST /api/companies`

Purpose:
- Create new company entry

### `GET /api/jobs`

Purpose:
- Return job postings

Supports:
- open or closed status
- company filter
- role filter
- eligibility filters

### `POST /api/jobs`

Purpose:
- Create job posting

### `GET /api/jobs/{id}`

Purpose:
- Return full job details

### `PUT /api/jobs/{id}/status`

Purpose:
- Update posting lifecycle state

## Application APIs

### `POST /api/applications`

Purpose:
- Submit a job application

Business rules:

- Student must exist
- Job must be open
- Student must satisfy eligibility rules
- Duplicate active application should be prevented

### `GET /api/applications/student/{student_id}`

Purpose:
- Fetch applications for a student

### `PUT /api/applications/{id}/status`

Purpose:
- Update application stage

Statuses:

- applied
- shortlisted
- interview
- offered
- rejected

### `GET /api/applications/job/{job_id}`

Purpose:
- Fetch all applications for a job

## Analytics APIs

### `GET /api/analytics/dashboard`

Purpose:
- Return top-level dashboard metrics

Example metrics:

- total students
- placed students
- placement percentage
- active companies
- active job postings
- average salary

### `GET /api/analytics/placement-stats`

Purpose:
- Return placement KPIs over selected time periods

### `GET /api/analytics/department/{dept}`

Purpose:
- Return department-level placement breakdown

### `GET /api/analytics/company-trends`

Purpose:
- Return hiring counts and trends by company and time

### `GET /api/analytics/salary-distribution`

Purpose:
- Return package distribution data for charts

## ML APIs

### `POST /api/ml/predict-placement`

Purpose:
- Predict placement probability

Input:
- student features or reference student ID

Output:
- probability
- confidence score or interval
- top influencing features

### `POST /api/ml/predict-salary`

Purpose:
- Predict expected salary range

Output:
- minimum salary
- median salary
- maximum salary

### `GET /api/ml/recommendations/{student_id}`

Purpose:
- Return recommended companies, roles, or skill improvements

### `POST /api/ml/skill-gap-analysis`

Purpose:
- Compare student profile with target role requirements

## Report APIs

### `GET /api/reports/generate`

Purpose:
- Generate standard report based on query parameters

### `POST /api/reports/custom`

Purpose:
- Build custom report definition

### `GET /api/reports/download/{report_id}`

Purpose:
- Download generated report file

## Recommended Validation Rules

- Email format validation
- Password strength validation
- CGPA and percentage ranges
- Valid enum values for roles, tiers, and statuses
- Non-negative salary and backlog values
- Deadline dates must not be invalid

## Error Handling Strategy

Recommended status codes:

- `200` successful GET or update
- `201` resource created
- `400` bad request
- `401` unauthenticated
- `403` unauthorized
- `404` not found
- `409` conflict
- `422` validation error
- `500` internal server error

## Interview Talking Points

- APIs are grouped by domain to keep service ownership clear.
- Analytics APIs are separated from transactional APIs because their query patterns differ.
- ML endpoints remain isolated so model lifecycle and prediction logging can evolve independently.
