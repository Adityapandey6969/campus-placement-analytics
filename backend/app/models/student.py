from app.core.extensions import db


class Student(db.Model):
    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), unique=True, nullable=False)
    roll_number = db.Column(db.String(50), unique=True, nullable=False)
    name = db.Column(db.String(255), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    batch_year = db.Column(db.Integer, nullable=False)
    cgpa = db.Column(db.Float, nullable=False, default=0)
    tenth_percentage = db.Column(db.Float, nullable=False, default=0)
    twelfth_percentage = db.Column(db.Float, nullable=False, default=0)
    backlogs = db.Column(db.Integer, nullable=False, default=0)
    resume_url = db.Column(db.String(500))
    skills = db.Column(db.Text, default="")

    user = db.relationship("User", back_populates="student")
    applications = db.relationship("Application", back_populates="student", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "roll_number": self.roll_number,
            "name": self.name,
            "department": self.department,
            "batch_year": self.batch_year,
            "cgpa": self.cgpa,
            "tenth_percentage": self.tenth_percentage,
            "twelfth_percentage": self.twelfth_percentage,
            "backlogs": self.backlogs,
            "resume_url": self.resume_url,
            "skills": [skill.strip() for skill in self.skills.split(",") if skill.strip()],
        }
