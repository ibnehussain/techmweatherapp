import sys
import os
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as c:
        yield c


def test_weather_missing_city(client):
    res = client.get('/api/weather')
    assert res.status_code == 400
    assert b'required' in res.data


def test_weather_invalid_units(client):
    res = client.get('/api/weather?city=London&units=kelvin')
    assert res.status_code == 400


def test_forecast_missing_city(client):
    res = client.get('/api/forecast')
    assert res.status_code == 400


def test_weather_invalid_city_chars(client):
    res = client.get('/api/weather?city=<script>')
    assert res.status_code == 400
