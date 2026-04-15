from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.models import Student, User, db
from schemas.schemas import StudentSchema

student_bp = Blueprint('students', __name__)
student_schema = StudentSchema()

@student_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    user_id = get_jwt_identity()
    student = Student.query.filter_by(user_id=user_id).first()
    if not student:
        # Create a skeleton student profile if not exists
        student = Student(user_id=user_id)
        db.session.add(student)
        db.session.commit()
    
    return jsonify(student_schema.dump(student)), 200

@student_bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    user_id = get_jwt_identity()
    data = request.get_json()
    student = Student.query.filter_by(user_id=user_id).first()
    
    if not student:
        return jsonify({"message": "Student not found"}), 404
    
    student.name = data.get('name', student.name)
    student.roll_number = data.get('roll_number', student.roll_number)
    student.department = data.get('department', student.department)
    student.batch_year = data.get('batch_year', student.batch_year)
    student.cgpa = data.get('cgpa', student.cgpa)
    student.tenth_percentage = data.get('tenth_percentage', student.tenth_percentage)
    student.twelfth_percentage = data.get('twelfth_percentage', student.twelfth_percentage)
    student.backlogs = data.get('backlogs', student.backlogs)
    
    db.session.commit()
    return jsonify(student_schema.dump(student)), 200
