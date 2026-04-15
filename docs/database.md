# Database Design

## Database Choice

MySQL is a practical fit because the core system is highly relational and transaction-heavy. The application manages users, students, jobs, applications, and placement outcomes, all of which have clear entity relationships and business constraints.

## Core Design Principles

- Normalize transactional data
- Use foreign keys for integrity
- Add indexes for common filters and joins
- Keep analytical queries efficient with proper aggregation and caching
- Support future auditing and soft deletion where needed

## Core Tables

## `users`

Purpose:
- Stores identity and platform role for every system user

Important fields:
- `user_id`
- `email`
- `password_hash`
- `role`
- `created_at`
- `last_login`

## `students`

Purpose:
- Stores student-specific academic and placement profile details

Important fields:
- `student_id`
- `user_id`
- `roll_number`
- `name`
- `department`
- `batch_year`
- `cgpa`
- `tenth_percentage`
- `twelfth_percentage`
- `backlogs`
- `resume_url`

Relationship:
- One `users` record to one `students` record for student accounts

## `companies`

Purpose:
- Stores company master data

Important fields:
- `company_id`
- `name`
- `industry`
- `tier`
- `website`

## `job_postings`

Purpose:
- Stores company job opportunities

Important fields:
- `job_id`
- `company_id`
- `role`
- `ctc_min`
- `ctc_max`
- `eligibility_cgpa`
- `required_skills`
- `application_deadline`
- `status`

Relationship:
- One company can have many jobs

## `applications`

Purpose:
- Tracks student applications for jobs

Important fields:
- `application_id`
- `student_id`
- `job_id`
- `status`
- `applied_date`

Relationship:
- Many students to many jobs through applications

## `placement_results`

Purpose:
- Stores final offer outcomes

Important fields:
- `result_id`
- `student_id`
- `company_id`
- `job_id`
- `package`
- `offer_date`
- `joining_date`

Use:
- Final placement reporting
- Salary analytics
- Historical training data for ML

## `skills`

Purpose:
- Stores student skill inventory and proficiency

Important fields:
- `skill_id`
- `student_id`
- `skill_name`
- `proficiency`
- `verified`

## `predictions`

Purpose:
- Logs model outputs for auditability and analytics

Important fields:
- `prediction_id`
- `student_id`
- `placement_probability`
- `predicted_salary_min`
- `predicted_salary_max`
- `model_version`
- `predicted_at`

## Entity Relationships

- One user may represent one student or other role-specific actor
- One company has many job postings
- One student has many skills
- One student can submit many applications
- One job can receive many applications
- One student may have one or more prediction records over time
- One placement result links a student, company, and job

## Recommended Additional Tables

To make the implementation stronger, these extra tables are recommended:

### `refresh_tokens`

Purpose:
- Revoke and rotate refresh tokens safely

### `student_projects`

Purpose:
- Store project count, complexity, and technology stack in structured form

### `student_certifications`

Purpose:
- Track certification metadata for ML features and profile display

### `interview_experiences`

Purpose:
- Store student interview feedback and experience logs

### `notifications`

Purpose:
- Manage in-app notification delivery state

### `audit_logs`

Purpose:
- Track sensitive operations such as role changes, status updates, and data exports

## Indexing Recommendations

Add indexes to support frequent queries:

- `users.email`
- `students.roll_number`
- `students.department`
- `students.batch_year`
- `companies.name`
- `job_postings.company_id`
- `job_postings.status`
- `applications.student_id`
- `applications.job_id`
- `applications.status`
- `placement_results.company_id`
- `placement_results.offer_date`
- `predictions.student_id`
- `predictions.predicted_at`

## Data Integrity Rules

- Email must be unique
- Roll number must be unique
- Foreign key links must exist
- CGPA and percentages should be range-validated
- Salary values should be non-negative
- Application duplication should be blocked where business rules require it

## Data Retention Considerations

- Keep historical predictions for explainability and model audits
- Do not hard delete sensitive academic records without policy checks
- Archive old reports and logs based on retention policy

## Interview Talking Points

- Relational modeling is a strong fit because placement operations are relationship-heavy.
- `applications` acts as the bridge table between students and job postings.
- `predictions` is intentionally stored separately because model output changes over time and must be auditable.
