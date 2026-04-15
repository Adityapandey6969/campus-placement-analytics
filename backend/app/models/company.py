from app.core.extensions import db


class Company(db.Model):
    __tablename__ = "companies"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), unique=True, nullable=False)
    industry = db.Column(db.String(100))
    tier = db.Column(db.String(50), nullable=False, default="tier2")
    website = db.Column(db.String(500))

    jobs = db.relationship("JobPosting", back_populates="company", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "industry": self.industry,
            "tier": self.tier,
            "website": self.website,
        }
