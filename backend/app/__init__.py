from datetime import datetime, timezone

from flask import Flask, jsonify
from dotenv import load_dotenv

from app.api import register_blueprints
from app.core.config import Config
from app.core.extensions import cors, db, jwt
from app.models import Company, JobPosting, Student, User


load_dotenv()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    jwt.init_app(app)
    cors.init_app(app, resources={r"/api/*": {"origins": app.config["CORS_ORIGINS"]}})

    register_blueprints(app)

    @app.get("/")
    def index():
        return jsonify({"success": True, "message": "Campus Placement Analytics API"})

    # Global error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({"success": False, "message": "Resource not found"}), 404

    @app.errorhandler(405)
    def method_not_allowed(error):
        return jsonify({"success": False, "message": "Method not allowed"}), 405

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return jsonify({"success": False, "message": "Internal server error"}), 500

    @app.errorhandler(400)
    def bad_request(error):
        return jsonify({"success": False, "message": "Bad request"}), 400

    with app.app_context():
        db.create_all()
        seed_initial_data()

    return app


def seed_initial_data():
    if User.query.first():
        return

    admin = User(email="admin@campus.local", role="admin")
    admin.set_password("Admin@123")

    officer = User(email="officer@campus.local", role="placement_officer")
    officer.set_password("Officer@123")

    student_user = User(email="student@campus.local", role="student")
    student_user.set_password("Student@123")

    db.session.add_all([admin, officer, student_user])
    db.session.flush()

    student = Student(
        user_id=student_user.id,
        roll_number="CSE001",
        name="Aarav Sharma",
        department="Computer Science",
        batch_year=2026,
        cgpa=8.7,
        tenth_percentage=91.2,
        twelfth_percentage=88.4,
        backlogs=0,
        resume_url="https://example.com/resume/aarav",
        skills="Python,React,SQL,Flask",
    )

    company = Company(
        name="TechNova Solutions",
        industry="Software",
        tier="tier1",
        website="https://technova.example.com",
    )

    db.session.add_all([student, company])
    db.session.flush()

    job = JobPosting(
        company_id=company.id,
        role="Software Engineer",
        ctc_min=8,
        ctc_max=14,
        eligibility_cgpa=7.5,
        required_skills="Python,Data Structures,SQL",
    )

    db.session.add(job)
    db.session.commit()
