from datetime import datetime, timezone

from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token, create_refresh_token, jwt_required

from app.core.extensions import db
from app.models import Student, User
from app.utils.validators import (
    validate_email,
    validate_password,
    validate_cgpa,
    validate_percentage,
    validate_batch_year,
    validate_backlogs,
)


auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.post("/register")
def register():
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")
    role = data.get("role", "student")

    if not email or not password:
        return jsonify({"success": False, "message": "Email and password are required"}), 400

    # Validate email and password
    is_valid, error_msg = validate_email(email)
    if not is_valid:
        return jsonify({"success": False, "message": error_msg}), 400
    
    is_valid, error_msg = validate_password(password)
    if not is_valid:
        return jsonify({"success": False, "message": error_msg}), 400

    if User.query.filter_by(email=email).first():
        return jsonify({"success": False, "message": "User already exists"}), 409

    user = User(email=email, role=role)
    user.set_password(password)
    db.session.add(user)
    db.session.flush()

    if role == "student":
        # Validate student data if provided
        cgpa = float(data.get("cgpa", 0))
        is_valid, error_msg = validate_cgpa(cgpa)
        if not is_valid:
            db.session.rollback()
            return jsonify({"success": False, "message": error_msg}), 400
        
        tenth = float(data.get("tenth_percentage", 0))
        is_valid, error_msg = validate_percentage(tenth)
        if not is_valid:
            db.session.rollback()
            return jsonify({"success": False, "message": error_msg}), 400
        
        twelfth = float(data.get("twelfth_percentage", 0))
        is_valid, error_msg = validate_percentage(twelfth)
        if not is_valid:
            db.session.rollback()
            return jsonify({"success": False, "message": error_msg}), 400
        
        batch_year = int(data.get("batch_year", 2026))
        is_valid, error_msg = validate_batch_year(batch_year)
        if not is_valid:
            db.session.rollback()
            return jsonify({"success": False, "message": error_msg}), 400
        
        backlogs = int(data.get("backlogs", 0))
        is_valid, error_msg = validate_backlogs(backlogs)
        if not is_valid:
            db.session.rollback()
            return jsonify({"success": False, "message": error_msg}), 400
        
        student = Student(
            user_id=user.id,
            roll_number=data.get("roll_number", f"ROLL-{user.id:04d}"),
            name=data.get("name", "New Student"),
            department=data.get("department", "Computer Science"),
            batch_year=batch_year,
            cgpa=cgpa,
            tenth_percentage=tenth,
            twelfth_percentage=twelfth,
            backlogs=backlogs,
            resume_url=data.get("resume_url"),
            skills=",".join(data.get("skills", [])),
        )
        db.session.add(student)

    db.session.commit()

    access_token = create_access_token(identity=str(user.id), additional_claims={"role": user.role})
    refresh_token = create_refresh_token(identity=str(user.id), additional_claims={"role": user.role})

    return jsonify(
        {
            "success": True,
            "message": "Registration successful",
            "data": {
                "user": user.to_dict(),
                "access_token": access_token,
                "refresh_token": refresh_token,
            },
        }
    ), 201


@auth_bp.post("/login")
def login():
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")

    user = User.query.filter_by(email=email).first()
    if not user or not user.check_password(password):
        return jsonify({"success": False, "message": "Invalid credentials"}), 401

    user.last_login = datetime.now(timezone.utc)
    db.session.commit()

    access_token = create_access_token(identity=str(user.id), additional_claims={"role": user.role})
    refresh_token = create_refresh_token(identity=str(user.id), additional_claims={"role": user.role})

    return jsonify(
        {
            "success": True,
            "message": "Login successful",
            "data": {
                "user": user.to_dict(),
                "student": user.student.to_dict() if user.student else None,
                "access_token": access_token,
                "refresh_token": refresh_token,
            },
        }
    )


@auth_bp.post("/refresh-token")
@jwt_required(refresh=True)
def refresh_token():
    from flask_jwt_extended import get_jwt, get_jwt_identity

    claims = get_jwt()
    identity = get_jwt_identity()
    access_token = create_access_token(identity=identity, additional_claims={"role": claims.get("role")})
    return jsonify({"success": True, "data": {"access_token": access_token}})


@auth_bp.post("/logout")
@jwt_required()
def logout():
    return jsonify({"success": True, "message": "Logout successful"})
