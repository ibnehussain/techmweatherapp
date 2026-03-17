"""Tests for the in-memory cities database and related endpoints."""

import sys
import os
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app import create_app
from db.cities_db import (
    get_all_cities,
    find_city,
    get_stub_weather,
    get_stub_forecast,
)


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as c:
        yield c


# ---------------------------------------------------------------------------
# Unit tests – cities_db helpers
# ---------------------------------------------------------------------------

def test_get_all_cities_returns_list():
    cities = get_all_cities()
    assert isinstance(cities, list)
    assert len(cities) >= 20


def test_get_all_cities_schema():
    for city in get_all_cities():
        assert 'id' in city
        assert 'name' in city
        assert 'country' in city
        assert 'lat' in city
        assert 'lon' in city


def test_find_city_known():
    city = find_city('London')
    assert city is not None
    assert city['name'] == 'London'
    assert city['country'] == 'GB'


def test_find_city_case_insensitive():
    assert find_city('tokyo') == find_city('Tokyo') == find_city('TOKYO')


def test_find_city_unknown():
    assert find_city('Atlantis') is None


def test_get_stub_weather_known_city():
    data = get_stub_weather('London', 'metric')
    assert data is not None
    assert data['city'] == 'London'
    assert data['country'] == 'GB'
    assert data['units'] == 'metric'
    assert data['source'] == 'in-memory-db'
    current = data['current']
    assert 'temperature' in current
    assert 'humidity' in current
    assert current['temp_unit'] == '°C'
    assert current['wind_unit'] == 'km/h'


def test_get_stub_weather_imperial():
    metric = get_stub_weather('London', 'metric')
    imperial = get_stub_weather('London', 'imperial')
    assert imperial['current']['temp_unit'] == '°F'
    assert imperial['current']['wind_unit'] == 'mph'
    # Fahrenheit temperature must be higher than Celsius for positive values
    assert imperial['current']['temperature'] > metric['current']['temperature']


def test_get_stub_weather_unknown_city():
    assert get_stub_weather('Atlantis') is None


def test_get_stub_forecast_known_city():
    data = get_stub_forecast('Tokyo', 'metric')
    assert data is not None
    assert data['city'] == 'Tokyo'
    assert len(data['forecast']) == 5
    for day in data['forecast']:
        assert 'date' in day
        assert 'high' in day
        assert 'low' in day
        assert 'condition' in day
        assert 'icon' in day
        assert day['temp_unit'] == '°C'


def test_get_stub_forecast_imperial():
    metric = get_stub_forecast('Dubai', 'metric')
    imperial = get_stub_forecast('Dubai', 'imperial')
    assert imperial['forecast'][0]['temp_unit'] == '°F'
    assert imperial['forecast'][0]['high'] > metric['forecast'][0]['high']


def test_get_stub_forecast_unknown_city():
    assert get_stub_forecast('Atlantis') is None


def test_all_cities_have_stub_weather():
    """Every city in the registry must have a matching stub weather entry."""
    for city in get_all_cities():
        assert get_stub_weather(city['name']) is not None, (
            f"No stub weather data for {city['name']}"
        )


def test_all_cities_have_stub_forecast():
    """Every city in the registry must have a matching stub forecast entry."""
    for city in get_all_cities():
        assert get_stub_forecast(city['name']) is not None, (
            f"No stub forecast data for {city['name']}"
        )


# ---------------------------------------------------------------------------
# Integration tests – /api/cities endpoint
# ---------------------------------------------------------------------------

def test_cities_endpoint_returns_200(client):
    res = client.get('/api/cities')
    assert res.status_code == 200


def test_cities_endpoint_returns_list(client):
    res = client.get('/api/cities')
    data = res.get_json()
    assert 'cities' in data
    assert isinstance(data['cities'], list)
    assert len(data['cities']) >= 20


def test_cities_endpoint_schema(client):
    res = client.get('/api/cities')
    for city in res.get_json()['cities']:
        assert 'id' in city
        assert 'name' in city
        assert 'country' in city


# ---------------------------------------------------------------------------
# Integration tests – in-memory DB fallback (no API key)
# ---------------------------------------------------------------------------

def test_weather_fallback_no_api_key(client):
    """When OWM_API_KEY is empty, weather data comes from the in-memory DB."""
    import routes.weather as rw
    from unittest.mock import patch
    with patch.object(rw.service, 'api_key', ''):
        from cache.cache_manager import cache_manager
        cache_manager.clear()
        res = client.get('/api/weather?city=London&units=metric')
        assert res.status_code == 200
        data = res.get_json()
        assert data['city'] == 'London'
        assert data.get('source') == 'in-memory-db'


def test_forecast_fallback_no_api_key(client):
    """When OWM_API_KEY is empty, forecast data comes from the in-memory DB."""
    import routes.weather as rw
    from unittest.mock import patch
    from cache.cache_manager import cache_manager
    with patch.object(rw.service, 'api_key', ''):
        cache_manager.clear()
        res = client.get('/api/forecast?city=Tokyo&units=metric')
        assert res.status_code == 200
        data = res.get_json()
        assert data['city'] == 'Tokyo'
        assert data.get('source') == 'in-memory-db'
        assert len(data['forecast']) == 5


def test_weather_fallback_city_not_found(client):
    """Unknown city with no API key returns 404."""
    import routes.weather as rw
    from unittest.mock import patch
    from cache.cache_manager import cache_manager
    with patch.object(rw.service, 'api_key', ''):
        cache_manager.clear()
        res = client.get('/api/weather?city=Atlantis&units=metric')
        assert res.status_code == 404
