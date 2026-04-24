from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.models import db, User, Student, Company, JobPosting, Application
from sqlalchemy import func

analytics_bp = Blueprint('analytics', __name__)

@analytics_bp.route('/dashboard', methods=['GET'])
@jwt_required()
def get_dashboard_analytics():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        # Optionally restrict to admin and placement_officer
        if user.role not in ['admin', 'placement_officer']:
            return jsonify({"message": "Unauthorized access to analytics"}), 403

        # Top-level KPIs
        total_students = Student.query.count()
        total_companies = Company.query.count()
        active_jobs = JobPosting.query.filter_by(status='open').count()
        
        placed_students = db.session.query(func.count(func.distinct(Student.student_id))) \
            .join(Application) \
            .filter(Application.status == 'offered').scalar() or 0

        # Department stats
        dept_total = db.session.query(Student.department, func.count(Student.student_id)) \
            .group_by(Student.department).all()
            
        dept_placed = db.session.query(Student.department, func.count(func.distinct(Student.student_id))) \
            .join(Application) \
            .filter(Application.status == 'offered') \
            .group_by(Student.department).all()

        dept_placed_dict = {dept: count for dept, count in dept_placed}
        
        department_stats = []
        for dept, total in dept_total:
            department_stats.append({
                "department": dept if dept else "Unknown",
                "total": total,
                "placed": dept_placed_dict.get(dept, 0)
            })

        # Application statuses
        app_statuses = db.session.query(Application.status, func.count(Application.application_id)) \
            .group_by(Application.status).all()
            
        application_stats = []
        for status, count in app_statuses:
            status_val = status if isinstance(status, str) else str(status)
            application_stats.append({
                "status": status_val,
                "count": count
            })

        return jsonify({
            "kpis": {
                "totalStudents": total_students,
                "placedStudents": placed_students,
                "totalCompanies": total_companies,
                "activeJobs": active_jobs
            },
            "departmentStats": department_stats,
            "applicationStats": application_stats
        }), 200

    except Exception as e:
        print("Analytics error:", e)
        return jsonify({"message": "Failed to fetch analytics"}), 500
