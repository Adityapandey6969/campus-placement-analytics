from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from app.core.extensions import db
from app.core.security import role_required
from app.models import Student
from app.utils.validators import (
    validate_backlogs,
    validate_cgpa,
    validate_percentage,
    validate_batch_year,
    validate_required_fields,
)


students_bp = Blueprint("students", __name__, url_prefix="/api/students")


@students_bp.get("")
@jwt_required()
def list_students():
    department = request.args.get("department")
    query = Student.query
    if department:
        query = query.filter_by(department=department)
    students = query.order_by(Student.name.asc()).all()
    return jsonify({"success": True, "data": [student.to_dict() for student in students]})


@students_bp.get("/<int:student_id>")
@jwt_required()
def get_student(student_id):
    student = Student.query.get_or_404(student_id)
    return jsonify({"success": True, "data": student.to_dict()})


@students_bp.post("")
@role_required("admin", "placement_officer")
def create_student():
    data = request.get_json() or {}
    
    # Validate required fields
    is_valid, error_msg = validate_required_fields(data, ["user_id", "roll_number", "name"])
    if not is_valid:
        return jsonify({"success": False, "message": error_msg}), 400
    
    # Validate numeric fields
    cgpa_val = float(data.get("cgpa", 0))
    is_valid, error_msg = validate_cgpa(cgpa_val)
    if not is_valid:
        return jsonify({"success": False, "message": error_msg}), 400
    
    is_valid, error_msg = validate_percentage(data.get("tenth_percentage", 0))
    if not is_valid:
        return jsonify({"success": False, "message": error_msg}), 400
    
    is_valid, error_msg = validate_percentage(data.get("twelfth_percentage", 0))
    if not is_valid:
        return jsonify({"success": False, "message": error_msg}), 400
    
    is_valid, error_msg = validate_batch_year(data.get("batch_year", 2026))
    if not is_valid:
        return jsonify({"success": False, "message": error_msg}), 400
    
    is_valid, error_msg = validate_backlogs(data.get("backlogs", 0))
    if not is_valid:
        return jsonify({"success": False, "message": error_msg}), 400
    
    student = Student(
        user_id=data["user_id"],
        roll_number=data["roll_number"],
        name=data["name"],
        department=data.get("department", "Computer Science"),
        batch_year=int(data.get("batch_year", 2026)),
        cgpa=cgpa_val,
        tenth_percentage=float(data.get("tenth_percentage", 0)),
        twelfth_percentage=float(data.get("twelfth_percentage", 0)),
        backlogs=int(data.get("backlogs", 0)),
        resume_url=data.get("resume_url"),
        skills=",".join(data.get("skills", [])),
    )
    db.session.add(student)
    db.session.commit()
    return jsonify({"success": True, "data": student.to_dict()}), 201


@students_bp.put("/<int:student_id>")
@jwt_required()
def update_student(student_id):
    student = Student.query.get_or_404(student_id)
    data = request.get_json() or {}

    for field in ["roll_number", "name", "department", "resume_url"]:
        if field in data:
            setattr(student, field, data[field])

    for field in ["batch_year", "backlogs"]:
        if field in data:
            is_valid, error_msg = (
                validate_batch_year(data[field])
                if field == "batch_year"
                else validate_backlogs(data[field])
            )
            if not is_valid:
                return jsonify({"success": False, "message": error_msg}), 400
            setattr(student, field, int(data[field]))

    for field in ["cgpa", "tenth_percentage", "twelfth_percentage"]:
        if field in data:
            is_valid, error_msg = (
                validate_cgpa(data[field])
                if field == "cgpa"
                else validate_percentage(data[field])
            )
            if not is_valid:
                return jsonify({"success": False, "message": error_msg}), 400
            setattr(student, field, float(data[field]))

    if "skills" in data:
        student.skills = ",".join(data["skills"])

    db.session.commit()
    return jsonify({"success": True, "data": student.to_dict()})


@students_bp.delete("/<int:student_id>")
@role_required("admin")
def delete_student(student_id):
    student = Student.query.get_or_404(student_id)
    db.session.delete(student)
    db.session.commit()
    return jsonify({"success": True, "message": "Student deleted successfully"})
