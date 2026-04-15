# Data Flow and Processing

## Overview

This document explains how data moves through the system from user actions to stored records, dashboards, and ML outputs.

## End-to-End Data Flow

### 1. User Interaction Layer

Users interact with the React frontend through:

- Forms
- Dashboards
- Tables
- Charts
- Export actions

The frontend validates basic inputs, manages auth state, and sends API requests to the backend.

### 2. API Gateway Layer

The Flask backend receives requests and applies:

- Authentication checks
- Authorization rules
- Request validation
- Business rules

Only valid and authorized requests proceed to service logic.

### 3. Business Logic Layer

Service modules process the request:

- Create or update records
- Check job eligibility
- Advance application status
- Aggregate analytics
- Trigger ML inference
- Generate reports

### 4. Persistence Layer

Validated data is written to MySQL:

- Users and profiles
- Companies and jobs
- Applications and results
- Skills and predictions
- Audit records and notifications

### 5. Analytics and Cache Layer

Frequently requested metrics are:

- Queried from MySQL
- Aggregated through service logic
- Optionally cached in Redis

This reduces repeated heavy queries.

### 6. ML Inference Layer

When a prediction is requested:

1. Backend collects student features.
2. Feature engineering transforms the data.
3. ML model generates probability or salary estimate.
4. Prediction is stored in the `predictions` table.
5. Result is returned to frontend.

## Functional Data Flows

## Student Profile Update Flow

1. Student edits profile.
2. Frontend sends `PUT /api/students/{id}`.
3. Backend validates input and ownership.
4. Database updates student record.
5. Optional cache invalidation occurs.
6. Updated profile is returned.

## Job Application Flow

1. Student views open jobs.
2. Student submits application.
3. Backend verifies job status and eligibility.
4. Application record is created.
5. Placement officer can later update status.
6. Final outcome may create placement result entry.

## Analytics Dashboard Flow

1. User opens dashboard.
2. Frontend requests analytics endpoints.
3. Backend checks cache or queries DB.
4. Aggregated data is returned.
5. Frontend renders charts and KPIs.

## Report Generation Flow

1. User selects report type or filters.
2. Backend gathers filtered data.
3. Report builder formats CSV, Excel, or PDF.
4. File is stored temporarily or in object storage.
5. Download link is returned.

## ML Training Pipeline Flow

This is an offline batch pipeline:

1. Extract historical data from MySQL.
2. Clean and prepare training dataset.
3. Engineer features.
4. Train and evaluate multiple models.
5. Save best-performing model.
6. Update model version metadata.
7. Deploy artifact to inference service.

## Cache Invalidation Strategy

Invalidate or refresh cache after:

- Job posting changes
- Application status changes
- Placement result creation
- Large data imports

## Background Processing Candidates

These tasks should run asynchronously when scale grows:

- Bulk CSV or Excel import
- PDF report generation
- Scheduled email dispatch
- Periodic analytics refresh
- Model retraining jobs

## Observability Flow

Important events to log:

- Login and logout attempts
- Student profile changes
- Job creation and status changes
- Application state transitions
- Prediction requests
- Report generation

## Interview Talking Points

- Operational transactions and analytics workloads have different access patterns, so caching and background jobs help preserve performance.
- ML training is offline because it is compute-heavy, while inference is online because users need quick responses.
