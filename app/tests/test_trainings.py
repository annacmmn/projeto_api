from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_trainings():
    response = client.get("/trainings")
    assert response.status_code == 200

def test_get_trainings_valid_cpf():
    response = client.get("/trainings?cpf=12345678900")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_trainings_invalid_cpf():
    response = client.get("/trainings?cpf=00000000000")
    assert response.status_code == 404
    assert response.json()["detail"] == "Usuário com CPF 00000000000 não encontrado"