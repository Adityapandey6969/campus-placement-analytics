from app import db
from datetime import datetime
from sqlalchemy import Enum

class User(db.Model):
    __tablename__ = 'users'
    user_id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(Enum('student', 'placement_officer', 'admin', 'company'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)

    student = db.relationship('Student', backref='user', uselist=False)

class Student(db.Model):
    __tablename__ = 'students'
    student_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'))
    roll_number = db.Column(db.String(50), unique=True)
    name = db.Column(db.String(255))
    department = db.Column(db.String(100))
    batch_year = db.Column(db.Integer)
    cgpa = db.Column(db.Numeric(3, 2))
    tenth_percentage = db.Column(db.Numeric(5, 2))
    twelfth_percentage = db.Column(db.Numeric(5, 2))
    backlogs = db.Column(db.Integer, default=0)
    resume_url = db.Column(db.String(500))

class Company(db.Model):
    __tablename__ = 'companies'
    company_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    industry = db.Column(db.String(100))
    tier = db.Column(Enum('tier1', 'tier2', 'tier3'))
    website = db.Column(db.String(500))

class JobPosting(db.Model):
    __tablename__ = 'job_postings'
    job_id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer, db.ForeignKey('companies.company_id', ondelete='CASCADE'))
    role = db.Column(db.String(255))
    ctc_min = db.Column(db.Numeric(10, 2))
    ctc_max = db.Column(db.Numeric(10, 2))
    eligibility_cgpa = db.Column(db.Numeric(3, 2))
    required_skills = db.Column(db.Text)
    application_deadline = db.Column(db.Date)
    status = db.Column(Enum('open', 'closed', 'completed'), default='open')

class Application(db.Model):
    __tablename__ = 'applications'
    application_id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.student_id', ondelete='CASCADE'))
    job_id = db.Column(db.Integer, db.ForeignKey('job_postings.job_id', ondelete='CASCADE'))
    status = db.Column(Enum('applied', 'shortlisted', 'interview', 'offered', 'rejected'), default='applied')
    applied_date = db.Column(db.DateTime, default=datetime.utcnow)

class Notification(db.Model):
    __tablename__ = 'notifications'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'))
    message = db.Column(db.String(500), nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
