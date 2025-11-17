import os
from fastapi.testclient import TestClient

os.environ['DATABASE_URL'] = 'sqlite:///:memory:'

from app.main import app
from app.db import init_db

init_db()

client = TestClient(app)

def test_crear_item_valido():
    payload = {"nombre": "Camisa", "descripcion": "Algodón", "precio": 19.99}
    r = client.post('/items', json=payload)
    assert r.status_code == 201
    assert r.json()['nombre'] == payload['nombre']

def test_crear_item_invalid_price():
    payload = {"nombre": "Zapatos", "precio": -5}
    r = client.post('/items', json=payload)
    assert r.status_code == 422
