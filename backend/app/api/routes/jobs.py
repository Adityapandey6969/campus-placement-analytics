from datetime import date

from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from app.core.extensions import db
from app.core.security import role_required
from app.models import JobPosting
from app.utils.validators import validate_cgpa, validate_ctc, validate_required_fields


jobs_bp = Blueprint("jobs", __name__, url_prefix="/api/jobs")


@jobs_bp.get("")
@jwt_required(optional=True)
def list_jobs():
    status = request.args.get("status")
    query = JobPosting.query
    if status:
        query = query.filter_by(status=status)
    jobs = query.order_by(JobPosting.application_deadline.asc()).all()
    return jsonify({"success": True, "data": [job.to_dict() for job in jobs]})


@jobs_bp.get("/<int:job_id>")
@jwt_required(optional=True)
def get_job(job_id):
    job = JobPosting.query.get_or_404(job_id)
    return jsonify({"success": True, "data": job.to_dict()})


@jobs_bp.post("")
@role_required("admin", "placement_officer", "company")
def create_job():
    data = request.get_json() or {}
    
    # Validate required fields
    is_valid, error_msg = validate_required_fields(data, ["company_id", "role"])
    if not is_valid:
        return jsonify({"success": False, "message": error_msg}), 400
    
    # Validate CTC range
    ctc_min = float(data.get("ctc_min", 0))
    ctc_max = float(data.get("ctc_max", 0))
    is_valid, error_msg = validate_ctc(ctc_min, ctc_max)
    if not is_valid:
        return jsonify({"success": False, "message": error_msg}), 400
    
    # Validate CGPA eligibility
    is_valid, error_msg = validate_cgpa(data.get("eligibility_cgpa", 0))
    if not is_valid:
        return jsonify({"success": False, "message": error_msg}), 400
    
    # Validate deadline date
    deadline = data.get("application_deadline")
    try:
        if deadline:
            deadline_date = date.fromisoformat(deadline)
            if deadline_date < date.today():
                return jsonify({"success": False, "message": "Application deadline cannot be in the past"}), 400
        else:
            deadline_date = date.today()
    except (ValueError, TypeError):
        return jsonify({"success": False, "message": "Invalid date format for application_deadline"}), 400
    
    job = JobPosting(
        company_id=data["company_id"],
        role=data["role"],
        ctc_min=ctc_min,
        ctc_max=ctc_max,
        eligibility_cgpa=float(data.get("eligibility_cgpa", 0)),
        required_skills=",".join(data.get("required_skills", [])),
        application_deadline=deadline_date,
        status=data.get("status", "open"),
    )
    db.session.add(job)
    db.session.commit()
    return jsonify({"success": True, "data": job.to_dict()}), 201


@jobs_bp.put("/<int:job_id>/status")
@role_required("admin", "placement_officer", "company")
def update_job_status(job_id):
    job = JobPosting.query.get_or_404(job_id)
    data = request.get_json() or {}
    job.status = data.get("status", job.status)
    db.session.commit()
    return jsonify({"success": True, "data": job.to_dict()})


@jobs_bp.put("/<int:job_id>")
@role_required("admin", "placement_officer", "company")
def update_job(job_id):
    job = JobPosting.query.get_or_404(job_id)
    data = request.get_json() or {}
    
    for field in ["role", "status"]:
        if field in data:
            setattr(job, field, data[field])
    
    if "required_skills" in data:
        job.required_skills = ",".join(data["required_skills"])
    
    if "ctc_min" in data or "ctc_max" in data:
        ctc_min = float(data.get("ctc_min", job.ctc_min))
        ctc_max = float(data.get("ctc_max", job.ctc_max))
        is_valid, error_msg = validate_ctc(ctc_min, ctc_max)
        if not is_valid:
            return jsonify({"success": False, "message": error_msg}), 400
        job.ctc_min = ctc_min
        job.ctc_max = ctc_max
    
    if "eligibility_cgpa" in data:
        is_valid, error_msg = validate_cgpa(data["eligibility_cgpa"])
        if not is_valid:
            return jsonify({"success": False, "message": error_msg}), 400
        job.eligibility_cgpa = float(data["eligibility_cgpa"])
    
    if "application_deadline" in data:
        try:
            deadline_date = date.fromisoformat(data["application_deadline"])
            if deadline_date < date.today():
                return jsonify({"success": False, "message": "Application deadline cannot be in the past"}), 400
            job.application_deadline = deadline_date
        except (ValueError, TypeError):
            return jsonify({"success": False, "message": "Invalid date format for application_deadline"}), 400
    
    db.session.commit()
    return jsonify({"success": True, "data": job.to_dict()})


@jobs_bp.delete("/<int:job_id>")
@role_required("admin")
def delete_job(job_id):
    job = JobPosting.query.get_or_404(job_id)
    db.session.delete(job)
    db.session.commit()
    return jsonify({"success": True, "message": "Job deleted successfully"})
