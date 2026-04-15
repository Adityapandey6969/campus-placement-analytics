"""Request validation decorators and utilities."""

from functools import wraps
from flask import jsonify, request


def validate_json(*schema_fields):
    """Decorator to validate JSON request data against schema fields."""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            data = request.get_json() or {}
            
            # Check for required fields
            missing_fields = [field for field in schema_fields if field not in data]
            if missing_fields:
                return jsonify({
                    "success": False,
                    "message": f"Missing required fields: {', '.join(missing_fields)}"
                }), 400
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator


def handle_validation_errors(errors_dict):
    """Convert validation errors to JSON response."""
    error_messages = []
    for field, error in errors_dict.items():
        error_messages.append(f"{field}: {error}")
    
    return jsonify({
        "success": False,
        "message": "Validation failed",
        "errors": errors_dict,
        "details": "; ".join(error_messages)
    }), 400
