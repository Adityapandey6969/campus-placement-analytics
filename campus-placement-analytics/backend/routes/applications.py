from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.models import Application, Student, JobPosting, db
from schemas.schemas import ApplicationSchema

app_bp = Blueprint('applications', __name__)
app_schema = ApplicationSchema()
apps_schema = ApplicationSchema(many=True)

@app_bp.route('/', methods=['GET'])
@jwt_required()
def get_applications():
    user_id = get_jwt_identity()
    student = Student.query.filter_by(user_id=user_id).first()
    if not student:
        return jsonify([]), 200
    
    applications = Application.query.filter_by(student_id=student.student_id).all()
    return jsonify(apps_schema.dump(applications)), 200

@app_bp.route('/apply', methods=['POST'])
@jwt_required()
def apply_job():
    user_id = get_jwt_identity()
    data = request.get_json()
    student = Student.query.filter_by(user_id=user_id).first()
    
    if not student:
        return jsonify({"message": "Student profile not found"}), 404
    
    # Check if already applied
    existing = Application.query.filter_by(
        student_id=student.student_id, 
        job_id=data.get('job_id')
    ).first()
    
    if existing:
        return jsonify({"message": "Already applied for this job"}), 400
    
    new_app = Application(
        student_id=student.student_id,
        job_id=data.get('job_id'),
        status='applied'
    )
    db.session.add(new_app)
    db.session.commit()
    return jsonify(app_schema.dump(new_app)), 201

@app_bp.route('/<int:id>/status', methods=['PUT'])
@jwt_required()
def update_status(id):
    from models.models import Notification, User
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    if user.role != 'placement_officer':
        return jsonify({'message': 'Unauthorized'}), 403
    data = request.get_json()
    application = Application.query.get(id)
    if not application:
        return jsonify({'message': 'Application not found'}), 404
    application.status = data.get('status', application.status)
    # Create Notification
    student = Student.query.get(application.student_id)
    if student:
        job = JobPosting.query.get(application.job_id)
        msg = f'Your application for {job.role} has been updated to {application.status}'
        notif = Notification(user_id=student.user_id, message=msg)
        db.session.add(notif)
    db.session.commit()
    return jsonify(app_schema.dump(application)), 200

