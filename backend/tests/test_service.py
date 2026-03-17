import sys
import os
from unittest.mock import patch, MagicMock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from services.weather_service import WeatherService


MOCK_CURRENT = {
    'name': 'London',
    'sys': {'country': 'GB'},
    'main': {
        'temp': 12.4, 'feels_like': 9.1, 'humidity': 78,
        'pressure': 1012, 'temp_max': 14, 'temp_min': 9,
    },
    'weather': [{'description': 'cloudy', 'icon': '04d'}],
    'wind': {'speed': 14},
    'visibility': 10000,
}

MOCK_FORECAST = {
    'city': {'name': 'London', 'country': 'GB'},
    'list': [
        {
            'dt_txt': '2026-03-17 12:00:00',
            'main': {'temp': 13.0, 'temp_max': 15.0, 'temp_min': 8.0},
            'weather': [{'description': 'rain', 'icon': '10d'}],
        }
    ],
}


def test_transform_current():
    service = WeatherService()
    result = service._transform_current(MOCK_CURRENT, 'metric')
    assert result['city'] == 'London'
    assert result['current']['temperature'] == 12
    assert result['current']['humidity'] == 78
    assert result['units'] == 'metric'


def test_transform_forecast():
    service = WeatherService()
    result = service._transform_forecast(MOCK_FORECAST, 'metric')
    assert result['city'] == 'London'
    assert len(result['forecast']) == 1
    assert result['forecast'][0]['high'] == 15


@patch('services.weather_service.requests.get')
def test_get_current_weather_success(mock_get):
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.json.return_value = MOCK_CURRENT
    mock_get.return_value = mock_resp

    service = WeatherService()
    data, status = service.get_current_weather('London', 'metric')
    assert status == 200
    assert data['city'] == 'London'


@patch('services.weather_service.requests.get')
def test_get_current_weather_city_not_found(mock_get):
    mock_resp = MagicMock()
    mock_resp.status_code = 404
    mock_get.return_value = mock_resp

    service = WeatherService()
    data, status = service.get_current_weather('Nonexistentcity', 'metric')
    assert status == 404
    assert 'error' in data
