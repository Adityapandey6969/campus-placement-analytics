from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
CORS(app)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'mysql+mysqlconnector://root:root_password@localhost/campus_placement')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'super-secret-key')

db = SQLAlchemy(app)
jwt = JWTManager(app)

from routes.auth import auth_bp
from routes.students import student_bp
from routes.companies import company_bp
from routes.jobs import job_bp
from routes.applications import app_bp
from routes.analytics import analytics_bp
from routes.predictions import predictions_bp
from routes.notifications import notifications_bp

app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(student_bp, url_prefix='/api/students')
app.register_blueprint(company_bp, url_prefix='/api/companies')
app.register_blueprint(job_bp, url_prefix='/api/jobs')
app.register_blueprint(app_bp, url_prefix='/api/applications')
app.register_blueprint(analytics_bp, url_prefix='/api/analytics')
app.register_blueprint(predictions_bp, url_prefix='/api/predictions')
app.register_blueprint(notifications_bp, url_prefix='/api/notifications')

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "message": "Campus Placement Analytics API is running"}), 200



if __name__ == '__main__':
    app.run(debug=True, port=5000)
