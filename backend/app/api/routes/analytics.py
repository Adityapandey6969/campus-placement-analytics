from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from sqlalchemy import func

from app.core.extensions import db
from app.models import Application, Company, JobPosting, Student


analytics_bp = Blueprint("analytics", __name__, url_prefix="/api/analytics")


@analytics_bp.get("/dashboard")
@jwt_required(optional=True)
def dashboard_metrics():
    total_students = Student.query.count()
    total_companies = Company.query.count()
    total_jobs = JobPosting.query.count()
    total_applications = Application.query.count()
    offered_count = Application.query.filter_by(status="offered").count()
    average_cgpa = db.session.query(func.avg(Student.cgpa)).scalar() or 0

    placement_rate = (offered_count / total_students * 100) if total_students else 0

    return jsonify(
        {
            "success": True,
            "data": {
                "total_students": total_students,
                "total_companies": total_companies,
                "total_jobs": total_jobs,
                "total_applications": total_applications,
                "offered_count": offered_count,
                "placement_rate": round(placement_rate, 2),
                "average_cgpa": round(float(average_cgpa), 2),
            },
        }
    )
