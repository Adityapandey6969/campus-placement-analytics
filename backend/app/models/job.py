from datetime import date

from app.core.extensions import db


class JobPosting(db.Model):
    __tablename__ = "job_postings"

    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer, db.ForeignKey("companies.id"), nullable=False)
    role = db.Column(db.String(255), nullable=False)
    ctc_min = db.Column(db.Float, nullable=False, default=0)
    ctc_max = db.Column(db.Float, nullable=False, default=0)
    eligibility_cgpa = db.Column(db.Float, nullable=False, default=0)
    required_skills = db.Column(db.Text, default="")
    application_deadline = db.Column(db.Date, default=date.today, nullable=False)
    status = db.Column(db.String(50), nullable=False, default="open")

    company = db.relationship("Company", back_populates="jobs")
    applications = db.relationship("Application", back_populates="job", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "company_id": self.company_id,
            "company_name": self.company.name if self.company else None,
            "role": self.role,
            "ctc_min": self.ctc_min,
            "ctc_max": self.ctc_max,
            "eligibility_cgpa": self.eligibility_cgpa,
            "required_skills": [skill.strip() for skill in self.required_skills.split(",") if skill.strip()],
            "application_deadline": self.application_deadline.isoformat(),
            "status": self.status,
        }
