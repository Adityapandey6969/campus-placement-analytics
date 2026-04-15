from datetime import datetime, timezone

from app.core.extensions import db


class Application(db.Model):
    __tablename__ = "applications"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey("job_postings.id"), nullable=False)
    status = db.Column(db.String(50), nullable=False, default="applied")
    applied_date = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))

    student = db.relationship("Student", back_populates="applications")
    job = db.relationship("JobPosting", back_populates="applications")

    __table_args__ = (
        db.UniqueConstraint("student_id", "job_id", name="uq_student_job_application"),
    )

    def to_dict(self):
        return {
            "id": self.id,
            "student_id": self.student_id,
            "student_name": self.student.name if self.student else None,
            "job_id": self.job_id,
            "job_role": self.job.role if self.job else None,
            "status": self.status,
            "applied_date": self.applied_date.isoformat(),
        }
