"""Request validation schemas for API endpoints."""

from app.utils.validators import (
    validate_email,
    validate_password,
    validate_cgpa,
    validate_percentage,
    validate_batch_year,
    validate_backlogs,
    validate_ctc,
    validate_required_fields,
)


class Schema:
    """Base schema class for request validation."""

    def __init__(self):
        self.errors = {}

    def validate(self, data):
        """Override in subclasses."""
        return len(self.errors) == 0


class UserSchema(Schema):
    """Schema for user creation and updates."""

    def validate(self, data):
        self.errors = {}
        
        is_valid, error = validate_required_fields(data, ["email", "password"])
        if not is_valid:
            self.errors["email"] = error
            return False
        
        is_valid, error = validate_email(data.get("email"))
        if not is_valid:
            self.errors["email"] = error
        
        is_valid, error = validate_password(data.get("password"))
        if not is_valid:
            self.errors["password"] = error
        
        return len(self.errors) == 0


class StudentSchema(Schema):
    """Schema for student creation and updates."""

    def validate(self, data, partial=False):
        self.errors = {}
        
        if not partial:
            is_valid, error = validate_required_fields(data, ["user_id", "roll_number", "name"])
            if not is_valid:
                self.errors["required"] = error
                return False
        
        if "cgpa" in data:
            is_valid, error = validate_cgpa(data["cgpa"])
            if not is_valid:
                self.errors["cgpa"] = error
        
        if "tenth_percentage" in data:
            is_valid, error = validate_percentage(data["tenth_percentage"])
            if not is_valid:
                self.errors["tenth_percentage"] = error
        
        if "twelfth_percentage" in data:
            is_valid, error = validate_percentage(data["twelfth_percentage"])
            if not is_valid:
                self.errors["twelfth_percentage"] = error
        
        if "batch_year" in data:
            is_valid, error = validate_batch_year(data["batch_year"])
            if not is_valid:
                self.errors["batch_year"] = error
        
        if "backlogs" in data:
            is_valid, error = validate_backlogs(data["backlogs"])
            if not is_valid:
                self.errors["backlogs"] = error
        
        return len(self.errors) == 0


class JobSchema(Schema):
    """Schema for job posting creation and updates."""

    def validate(self, data, partial=False):
        self.errors = {}
        
        if not partial:
            is_valid, error = validate_required_fields(data, ["company_id", "role"])
            if not is_valid:
                self.errors["required"] = error
                return False
        
        if "ctc_min" in data or "ctc_max" in data:
            ctc_min = float(data.get("ctc_min", 0))
            ctc_max = float(data.get("ctc_max", 0))
            is_valid, error = validate_ctc(ctc_min, ctc_max)
            if not is_valid:
                self.errors["ctc"] = error
        
        if "eligibility_cgpa" in data:
            is_valid, error = validate_cgpa(data["eligibility_cgpa"])
            if not is_valid:
                self.errors["eligibility_cgpa"] = error
        
        return len(self.errors) == 0


class ApplicationSchema(Schema):
    """Schema for job application."""

    def validate(self, data):
        self.errors = {}
        
        is_valid, error = validate_required_fields(data, ["student_id", "job_id"])
        if not is_valid:
            self.errors["required"] = error
            return False
        
        return True


class CompanySchema(Schema):
    """Schema for company creation and updates."""

    def validate(self, data, partial=False):
        self.errors = {}
        
        if not partial:
            is_valid, error = validate_required_fields(data, ["name"])
            if not is_valid:
                self.errors["required"] = error
                return False
        
        return True
