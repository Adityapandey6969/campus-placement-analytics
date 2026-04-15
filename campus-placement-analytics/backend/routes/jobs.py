from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from models.models import JobPosting, Company, db
from schemas.schemas import JobPostingSchema

job_bp = Blueprint('jobs', __name__)
job_schema = JobPostingSchema()
jobs_schema = JobPostingSchema(many=True)

@job_bp.route('/', methods=['GET'])
@jwt_required()
def get_jobs():
    jobs = JobPosting.query.all()
    # In a real app, you'd join with Company to get company names
    return jsonify(jobs_schema.dump(jobs)), 200

@job_bp.route('/', methods=['POST'])
@jwt_required()
def add_job():
    data = request.get_json()
    new_job = JobPosting(
        company_id=data.get('company_id'),
        role=data.get('role'),
        ctc_min=data.get('ctc_min'),
        ctc_max=data.get('ctc_max'),
        eligibility_cgpa=data.get('eligibility_cgpa'),
        required_skills=data.get('required_skills'),
        application_deadline=data.get('application_deadline')
    )
    db.session.add(new_job)
    db.session.commit()
    return jsonify(job_schema.dump(new_job)), 201
