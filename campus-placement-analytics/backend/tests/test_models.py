import pytest
from app import db
from models.models import User, Student, Company, JobPosting

def test_user_creation(client):
    user = User.query.filter_by(email='test@example.com').first()
    assert user is not None
    assert user.role == 'student'

def test_student_profile(client):
    user = User.query.filter_by(email='test@example.com').first()
    
    student = Student(
        user_id=user.user_id,
        name='Test Student',
        cgpa=8.5,
        department='Computer Science'
    )
    db.session.add(student)
    db.session.commit()
    
    saved_student = Student.query.filter_by(user_id=user.user_id).first()
    assert saved_student.name == 'Test Student'
    assert float(saved_student.cgpa) == 8.5

def test_company_and_job_creation(client):
    company = Company(
        name='Tech Corp',
        tier='tier1'
    )
    db.session.add(company)
    db.session.commit()
    
    assert company.company_id is not None
    
    job = JobPosting(
        company_id=company.company_id,
        role='Software Engineer',
        ctc_min=10.0,
        ctc_max=15.0,
        status='open'
    )
    db.session.add(job)
    db.session.commit()
    
    assert job.job_id is not None
    assert job.role == 'Software Engineer'
