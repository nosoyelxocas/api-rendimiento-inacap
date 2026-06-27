import pytest
from api_ejemplo_arreglado import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client_test:
        yield client_test


def test_calculo_descuento_porcentual_exacto(client):

    payload = {
        "precio": 1000,
        "cantidad": 5,
        "descuento": 10
    }
    response = client.post('/calcular', json=payload)
    data = response.get_json()
    
    assert response.status_code == 200
    assert data["total_calculado"] == 4500.0


def test_bloqueo_valores_negativos_limite(client):
    payload = {
        "nombre": "Producto Prueba",
        "precio": -500,
        "cantidad": 10,
        "descuento": 0,
        "vencimiento": "2026-12-31"
    }
    response = client.post('/registrar', json=payload)
    data = response.get_json()
    
    assert response.status_code == 400
    assert "Excepción de rango numérico" in data["error"]
    