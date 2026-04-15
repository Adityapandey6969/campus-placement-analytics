"""Input validation utilities for API endpoints."""


def validate_cgpa(cgpa):
    """Validate CGPA value (0-10)."""
    try:
        cgpa = float(cgpa)
        if cgpa < 0 or cgpa > 10:
            return False, "CGPA must be between 0 and 10"
        return True, None
    except (ValueError, TypeError):
        return False, "CGPA must be a valid number"


def validate_percentage(percentage):
    """Validate percentage value (0-100)."""
    try:
        percentage = float(percentage)
        if percentage < 0 or percentage > 100:
            return False, "Percentage must be between 0 and 100"
        return True, None
    except (ValueError, TypeError):
        return False, "Percentage must be a valid number"


def validate_ctc(ctc_min, ctc_max):
    """Validate CTC range."""
    try:
        ctc_min = float(ctc_min)
        ctc_max = float(ctc_max)
        if ctc_min < 0 or ctc_max < 0:
            return False, "CTC values must be positive"
        if ctc_min > ctc_max:
            return False, "Minimum CTC cannot be greater than maximum CTC"
        return True, None
    except (ValueError, TypeError):
        return False, "CTC values must be valid numbers"


def validate_batch_year(year):
    """Validate batch year."""
    try:
        year = int(year)
        if year < 2020 or year > 2030:
            return False, "Batch year must be between 2020 and 2030"
        return True, None
    except (ValueError, TypeError):
        return False, "Batch year must be a valid integer"


def validate_backlogs(backlogs):
    """Validate backlogs count."""
    try:
        backlogs = int(backlogs)
        if backlogs < 0:
            return False, "Backlogs cannot be negative"
        return True, None
    except (ValueError, TypeError):
        return False, "Backlogs must be a valid integer"


def validate_email(email):
    """Validate email format."""
    if not email or "@" not in email or "." not in email:
        return False, "Invalid email format"
    return True, None


def validate_password(password):
    """Validate password strength."""
    if not password or len(password) < 6:
        return False, "Password must be at least 6 characters long"
    return True, None


def validate_required_fields(data, required_fields):
    """Validate that all required fields are present."""
    missing = [field for field in required_fields if field not in data]
    if missing:
        return False, f"Missing required fields: {', '.join(missing)}"
    return True, None
