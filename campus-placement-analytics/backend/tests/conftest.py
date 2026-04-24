import pytest
from app import app, db
from models.models import User
import bcrypt

@pytest.fixture
def client():
    # Configure app for testing
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['JWT_SECRET_KEY'] = 'test-secret-key'

    with app.test_client() as client:
        with app.app_context():
            # Create all tables
            db.create_all()
            
            # Seed a test user
            hashed = bcrypt.hashpw('TestPass@123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
            test_user = User(email='test@example.com', password_hash=hashed, role='student')
            db.session.add(test_user)
            db.session.commit()
            
            yield client
            
            # Clean up after test
            db.session.remove()
            db.drop_all()

@pytest.fixture
def auth_headers(client):
    response = client.post('/api/auth/login', json={
        'email': 'test@example.com',
        'password': 'TestPass@123'
    })
    token = response.json.get('access_token')
    return {'Authorization': f'Bearer {token}'}
