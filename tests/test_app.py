import os
import sys
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app, programs

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_get(client):
    """Test GET request to home page"""
    response = client.get('/')
    assert response.status_code == 200
    assert b'ACEest Functional Fitness System' in response.data
    assert b'Client Summary' in response.data

def test_save_client(client):
    """Test saving a new client"""
    response = client.post('/', data={
        'action': 'save_client',
        'name': 'John Doe',
        'age': '25',
        'weight': '70',
        'program': 'Fat Loss (FL)'
    })
    assert response.status_code == 200
    assert b'Client data saved successfully.' in response.data

def test_load_client(client):
    """Test loading an existing client"""
    # First save a client
    client.post('/', data={
        'action': 'save_client',
        'name': 'Jane Doe',
        'age': '30',
        'weight': '65',
        'program': 'Muscle Gain (MG)'
    })
    # Then load it
    response = client.post('/', data={
        'action': 'load_client',
        'name': 'Jane Doe'
    })
    assert response.status_code == 200
    assert b'Jane Doe' in response.data
    assert b'30' in response.data
    assert b'2275' in response.data

def test_load_nonexistent_client(client):
    """Test loading a client that doesn't exist"""
    response = client.post('/', data={
        'action': 'load_client',
        'name': 'Nonexistent'
    })
    assert response.status_code == 200
    assert b'Client not found.' in response.data

def test_save_progress(client):
    """Test saving weekly progress"""
    response = client.post('/', data={
        'action': 'save_progress',
        'name': 'John Doe',
        'adherence': '85'
    })
    assert response.status_code == 200
    assert b'Weekly progress saved.' in response.data

def test_static_css_loaded(client):
    """Test that static CSS file is served correctly"""
    response = client.get('/static/style.css')
    assert response.status_code == 200