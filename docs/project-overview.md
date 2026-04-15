# Project Overview

## Vision

Campus Placement Analytics System is designed to digitize and optimize the college placement lifecycle. It is not only a management portal but also a decision-support system that helps institutions improve placement outcomes using analytics and machine learning.

## Primary Stakeholders

- Students
- Placement officers
- Administrators
- Company representatives

## Business Value

- Reduces dependency on spreadsheets and manual coordination
- Improves visibility into placement progress
- Helps identify high-risk and high-potential student groups
- Supports targeted training and strategic company engagement
- Makes reporting faster and more reliable

## Product Scope

### In Scope

- Authentication and user management
- Student profiles
- Company and job management
- Application tracking
- Placement result tracking
- Analytics dashboards
- ML-based predictions and recommendations
- Report generation and export

### Out of Scope for Initial MVP

- Mobile apps
- Real-time chat
- Blockchain credential verification
- External social platform integrations
- Advanced AI resume screening

## High-Level Workflow

1. Users authenticate into the system.
2. Students maintain profiles and apply for jobs.
3. Placement officers manage jobs, company data, schedules, and outcomes.
4. Operational data is stored in MySQL.
5. Analytics services aggregate data for dashboards.
6. ML services use student and historical placement data to generate predictions.
7. Reports are generated for operational and strategic use.

## Product Modules Explained

### 1. Student Profile Management

This module acts as the academic and employability profile for each student. It stores structured information that later feeds both job eligibility logic and ML predictions.

Key capabilities:

- Personal and academic data
- Skills and certifications
- Project history
- Resume management
- Interview experience logs

### 2. Placement Data Management

This module tracks the operational placement process from company onboarding to final offer outcomes.

Key capabilities:

- Company directory
- Job posting management
- Eligibility configuration
- Student applications
- Interview schedule tracking
- Offer result recording

### 3. Analytics Dashboard

This module converts raw placement data into decision-ready visualizations and KPIs.

Key capabilities:

- Placement conversion rates
- Department performance comparison
- Salary distribution
- Company hiring trends
- Year-over-year placement performance

### 4. ML Prediction Engine

This module provides predictive and prescriptive intelligence.

Key capabilities:

- Placement probability prediction
- Salary range estimation
- Student-job matching
- Skill-gap analysis
- Personalized recommendations

### 5. Reporting System

This module supports administrative communication and data export needs.

Key capabilities:

- Automated reports
- Custom report generation
- Downloadable CSV, Excel, and PDF output
- Scheduled reports and email notifications

## Success Indicators

- High adoption across students and placement staff
- Faster report generation
- Better visibility into bottlenecks
- Strong predictive model accuracy
- Reduced manual effort in placement operations
