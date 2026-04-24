def test_login_success(client):
    response = client.post('/api/auth/login', json={
        'email': 'test@example.com',
        'password': 'TestPass@123'
    })
    assert response.status_code == 200
    assert 'access_token' in response.json

def test_login_failure(client):
    response = client.post('/api/auth/login', json={
        'email': 'test@example.com',
        'password': 'WrongPassword'
    })
    assert response.status_code == 401
    assert 'message' in response.json

def test_register_success(client):
    response = client.post('/api/auth/register', json={
        'email': 'newuser@example.com',
        'password': 'NewUser@123',
        'role': 'student'
    })
    assert response.status_code == 201
    assert 'message' in response.json

def test_health_check(client):
    response = client.get('/api/health')
    assert response.status_code == 200
    assert response.json.get('status') == 'healthy'
