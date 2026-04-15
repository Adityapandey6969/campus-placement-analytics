from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from app.core.extensions import db
from app.core.security import role_required
from app.models import Company
from app.utils.validators import validate_required_fields


companies_bp = Blueprint("companies", __name__, url_prefix="/api/companies")


@companies_bp.get("")
@jwt_required()
def list_companies():
    companies = Company.query.order_by(Company.name.asc()).all()
    return jsonify({"success": True, "data": [company.to_dict() for company in companies]})


@companies_bp.get("/<int:company_id>")
@jwt_required()
def get_company(company_id):
    company = Company.query.get_or_404(company_id)
    return jsonify({"success": True, "data": company.to_dict()})


@companies_bp.post("")
@role_required("admin", "placement_officer")
def create_company():
    data = request.get_json() or {}
    
    is_valid, error_msg = validate_required_fields(data, ["name"])
    if not is_valid:
        return jsonify({"success": False, "message": error_msg}), 400
    
    # Check if company already exists
    if Company.query.filter_by(name=data["name"]).first():
        return jsonify({"success": False, "message": "Company already exists"}), 409
    
    company = Company(
        name=data["name"],
        industry=data.get("industry"),
        tier=data.get("tier", "tier2"),
        website=data.get("website"),
    )
    db.session.add(company)
    db.session.commit()
    return jsonify({"success": True, "data": company.to_dict()}), 201


@companies_bp.put("/<int:company_id>")
@role_required("admin", "placement_officer")
def update_company(company_id):
    company = Company.query.get_or_404(company_id)
    data = request.get_json() or {}
    
    for field in ["name", "industry", "tier", "website"]:
        if field in data:
            setattr(company, field, data[field])
    
    db.session.commit()
    return jsonify({"success": True, "data": company.to_dict()})


@companies_bp.delete("/<int:company_id>")
@role_required("admin")
def delete_company(company_id):
    company = Company.query.get_or_404(company_id)
    db.session.delete(company)
    db.session.commit()
    return jsonify({"success": True, "message": "Company deleted successfully"})
