import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_page(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b"Student Management System" in response.data

def test_health_check(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert b"healthy" in response.data

def test_add_student(client):
    response = client.post('/add', data={'name': 'Druthi'})
    assert response.status_code == 302
    assert response.location == '/'