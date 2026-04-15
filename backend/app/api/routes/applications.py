from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from sqlalchemy.exc import IntegrityError

from app.core.extensions import db
from app.core.security import role_required
from app.models import Application, JobPosting, Student, User


applications_bp = Blueprint("applications", __name__, url_prefix="/api/applications")


@applications_bp.get("")
@jwt_required()
def list_applications():
    applications = Application.query.all()
    return jsonify({"success": True, "data": [application.to_dict() for application in applications]})


@applications_bp.post("")
@jwt_required()
def apply_for_job():
    data = request.get_json() or {}
    user_id = int(get_jwt_identity())
    claims = get_jwt()
    student_id = data.get("student_id")
    
    # Authorization check: user can only apply for themselves unless they're admin/placement_officer
    if claims.get("role") == "student" and user_id != int(student_id):
        return jsonify({"success": False, "message": "Cannot apply on behalf of another student"}), 403
    
    student = Student.query.get_or_404(student_id)
    job = JobPosting.query.get_or_404(data["job_id"])

    if job.status != "open":
        return jsonify({"success": False, "message": "Job is not open for applications"}), 400

    if student.cgpa < job.eligibility_cgpa:
        return jsonify({"success": False, "message": "Student does not meet CGPA eligibility"}), 400

    application = Application(student_id=student.id, job_id=job.id)
    db.session.add(application)

    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({"success": False, "message": "Application already exists"}), 409

    return jsonify({"success": True, "data": application.to_dict()}), 201


@applications_bp.get("/student/<int:student_id>")
@jwt_required()
def list_student_applications(student_id):
    applications = Application.query.filter_by(student_id=student_id).all()
    return jsonify({"success": True, "data": [application.to_dict() for application in applications]})


@applications_bp.get("/job/<int:job_id>")
@role_required("admin", "placement_officer", "company")
def list_job_applications(job_id):
    applications = Application.query.filter_by(job_id=job_id).all()
    return jsonify({"success": True, "data": [application.to_dict() for application in applications]})


@applications_bp.get("/<int:application_id>")
@jwt_required()
def get_application(application_id):
    application = Application.query.get_or_404(application_id)
    return jsonify({"success": True, "data": application.to_dict()})


@applications_bp.put("/<int:application_id>/status")
@role_required("admin", "placement_officer", "company")
def update_application_status(application_id):
    application = Application.query.get_or_404(application_id)
    data = request.get_json() or {}
    application.status = data.get("status", application.status)
    db.session.commit()
    return jsonify({"success": True, "data": application.to_dict()})


@applications_bp.delete("/<int:application_id>")
@role_required("admin", "placement_officer")
def delete_application(application_id):
    application = Application.query.get_or_404(application_id)
    db.session.delete(application)
    db.session.commit()
    return jsonify({"success": True, "message": "Application deleted successfully"})
