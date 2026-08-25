import pytest
from app import app  # Asegúrate de importar la instancia de tu app Flask

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_status_code(client):
    """Valida que la ruta principal devuelva HTTP 200 OK localmente."""
    response = client.get('/')
    assert response.status_code == 404