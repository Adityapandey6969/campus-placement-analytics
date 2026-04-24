-- Create Database
CREATE DATABASE IF NOT EXISTS campus_placement;
USE campus_placement;

-- Users Table
CREATE TABLE IF NOT EXISTS users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('student', 'placement_officer', 'admin', 'company') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP NULL
);

-- Students Table
CREATE TABLE IF NOT EXISTS students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    roll_number VARCHAR(50) UNIQUE,
    name VARCHAR(255),
    department VARCHAR(100),
    batch_year INT,
    cgpa DECIMAL(3,2),
    tenth_percentage DECIMAL(5,2),
    twelfth_percentage DECIMAL(5,2),
    backlogs INT DEFAULT 0,
    resume_url VARCHAR(500),
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Companies Table
CREATE TABLE IF NOT EXISTS companies (
    company_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255) NOT NULL,
    industry VARCHAR(100),
    tier ENUM('tier1', 'tier2', 'tier3'),
    website VARCHAR(500)
);

-- Job Postings Table
CREATE TABLE IF NOT EXISTS job_postings (
    job_id INT PRIMARY KEY AUTO_INCREMENT,
    company_id INT,
    role VARCHAR(255),
    ctc_min DECIMAL(10,2),
    ctc_max DECIMAL(10,2),
    eligibility_cgpa DECIMAL(3,2),
    required_skills TEXT,
    application_deadline DATE,
    status ENUM('open', 'closed', 'completed') DEFAULT 'open',
    FOREIGN KEY (company_id) REFERENCES companies(company_id) ON DELETE CASCADE
);

-- Applications Table
CREATE TABLE IF NOT EXISTS applications (
    application_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    job_id INT,
    status ENUM('applied', 'shortlisted', 'interview', 'offered', 'rejected') DEFAULT 'applied',
    applied_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (job_id) REFERENCES job_postings(job_id) ON DELETE CASCADE
);

-- Placement Results Table
CREATE TABLE IF NOT EXISTS placement_results (
    result_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    company_id INT,
    job_id INT,
    package DECIMAL(10,2),
    offer_date DATE,
    joining_date DATE,
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (company_id) REFERENCES companies(company_id) ON DELETE CASCADE,
    FOREIGN KEY (job_id) REFERENCES job_postings(job_id) ON DELETE CASCADE
);

-- Skills Table
CREATE TABLE IF NOT EXISTS skills (
    skill_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    skill_name VARCHAR(100),
    proficiency ENUM('beginner', 'intermediate', 'advanced', 'expert'),
    verified BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
);

-- ML Predictions Table
CREATE TABLE IF NOT EXISTS predictions (
    prediction_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    placement_probability DECIMAL(5,2),
    predicted_salary_min DECIMAL(10,2),
    predicted_salary_max DECIMAL(10,2),
    model_version VARCHAR(50),
    predicted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
);

-- Notifications Table
CREATE TABLE IF NOT EXISTS notifications (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    message VARCHAR(500) NOT NULL,
    is_read BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);
