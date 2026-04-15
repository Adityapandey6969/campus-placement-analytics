from app.api.routes.analytics import analytics_bp
from app.api.routes.applications import applications_bp
from app.api.routes.auth import auth_bp
from app.api.routes.companies import companies_bp
from app.api.routes.health import health_bp
from app.api.routes.jobs import jobs_bp
from app.api.routes.students import students_bp


def register_blueprints(app):
    app.register_blueprint(health_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(students_bp)
    app.register_blueprint(companies_bp)
    app.register_blueprint(jobs_bp)
    app.register_blueprint(applications_bp)
    app.register_blueprint(analytics_bp)
