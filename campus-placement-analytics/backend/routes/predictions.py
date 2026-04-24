from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.models import User, Student
import requests
import os

predictions_bp = Blueprint('predictions', __name__)

ML_SERVICE_URL = os.getenv('ML_SERVICE_URL', 'http://ml:5001')

@predictions_bp.route('/student/<int:student_id>', methods=['GET'])
@jwt_required()
def get_prediction(student_id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        # Only admin, placement_officer, or the student themselves can view their prediction
        student = Student.query.get(student_id)
        if not student:
            return jsonify({"message": "Student not found"}), 404
            
        if user.role == 'student' and student.user_id != user.user_id:
            return jsonify({"message": "Unauthorized"}), 403

        # Prepare payload for ML service
        payload = {
            "cgpa": float(student.cgpa or 0),
            "tenth_percentage": float(student.tenth_percentage or 0),
            "twelfth_percentage": float(student.twelfth_percentage or 0),
            "backlogs": int(student.backlogs or 0)
        }

        # Make request to ML service
        try:
            response = requests.post(f"{ML_SERVICE_URL}/predict", json=payload, timeout=5)
            response.raise_for_status()
            ml_data = response.json()
            return jsonify(ml_data), 200
        except requests.exceptions.RequestException as e:
            print("ML Service request failed:", e)
            return jsonify({"message": "Prediction service is currently unavailable"}), 503

    except Exception as e:
        print("Error fetching prediction:", e)
        return jsonify({"message": "An error occurred"}), 500
