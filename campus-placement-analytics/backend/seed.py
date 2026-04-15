from app import app
from models.models import db, Company, JobPosting, User, Student
from datetime import datetime, timedelta
import random

def seed_data():
    with app.app_context():
        # Clear existing data (optional, be careful)
        # db.drop_all()
        # db.create_all()

        print("Seeding database...")

        # 1. Create Mock Companies
        companies = [
            Company(name="Google", industry="Software", tier="tier1", website="https://google.com"),
            Company(name="Microsoft", industry="Software", tier="tier1", website="https://microsoft.com"),
            Company(name="Amazon", industry="E-commerce", tier="tier1", website="https://amazon.com"),
            Company(name="TCS", industry="IT Services", tier="tier3", website="https://tcs.com"),
            Company(name="Infosys", industry="IT Services", tier="tier3", website="https://infosys.com"),
            Company(name="Zomato", industry="Food Tech", tier="tier2", website="https://zomato.com"),
        ]
        
        for c in companies:
            if not Company.query.filter_by(name=c.name).first():
                db.session.add(c)
        
        db.session.commit()
        print("Companies seeded.")

        # 2. Create Mock Jobs
        company_records = Company.query.all()
        roles = ["Software Engineer", "Data Analyst", "Product Manager", "SRE", "Frontend Developer", "Backend Developer"]
        
        for i in range(15):
            comp = random.choice(company_records)
            job = JobPosting(
                company_id=comp.company_id,
                role=random.choice(roles),
                ctc_min=random.randint(6, 15),
                ctc_max=random.randint(16, 45),
                eligibility_cgpa=random.uniform(6.5, 8.5),
                required_skills="Python, React, SQL, Java",
                application_deadline=datetime.now() + timedelta(days=random.randint(5, 30))
            )
            db.session.add(job)
        
        db.session.commit()
        print("Jobs seeded.")
        print("Seeding complete!")

if __name__ == "__main__":
    seed_data()
