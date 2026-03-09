import os
import sys
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        with client.session_transaction() as sess:
            sess['user'] = 'admin'
            sess['role'] = 'Admin'
        yield client

def test_login_get(client):
    """Test GET request to login page"""
    response = client.get('/login')
    assert response.status_code == 200
    assert b'ACEest Login' in response.data

def test_login_post_success(client):
    """Test successful login"""
    response = client.post('/login', data={'username': 'admin', 'password': 'admin'})
    assert response.status_code == 302 

def test_login_post_fail(client):
    """Test failed login"""
    response = client.post('/login', data={'username': 'wrong', 'password': 'wrong'})
    assert response.status_code == 200
    assert b'Invalid credentials' in response.data

def test_dashboard_get(client):
    """Test GET request to dashboard"""
    response = client.get('/')
    assert response.status_code == 200
    assert b'ACEest Dashboard' in response.data

def test_add_client(client):
    """Test adding a client"""
    response = client.post('/add_client', data={'name': 'Test Client'})
    assert response.status_code == 302

def test_add_workout(client):
    """Test adding a workout"""
    with client.session_transaction() as sess:
        sess['client'] = 'Test Client'
    response = client.post('/add_workout', data={
        'date': '2023-10-01',
        'workout_type': 'Strength',
        'duration': '60',
        'notes': 'Test workout'
    })
    assert response.status_code == 302

def test_static_css_loaded(client):
    """Test that static CSS file is served correctly"""
    response = client.get('/static/style.css')
    assert response.status_code == 200