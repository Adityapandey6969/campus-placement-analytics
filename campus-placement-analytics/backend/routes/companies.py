from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from models.models import Company, db
from schemas.schemas import CompanySchema

company_bp = Blueprint('companies', __name__)
company_schema = CompanySchema()
companies_schema = CompanySchema(many=True)

@company_bp.route('/', methods=['GET'])
@jwt_required()
def get_companies():
    companies = Company.query.all()
    return jsonify(companies_schema.dump(companies)), 200

@company_bp.route('/', methods=['POST'])
@jwt_required()
def add_company():
    data = request.get_json()
    new_company = Company(
        name=data.get('name'),
        industry=data.get('industry'),
        tier=data.get('tier'),
        website=data.get('website')
    )
    db.session.add(new_company)
    db.session.commit()
    return jsonify(company_schema.dump(new_company)), 201
