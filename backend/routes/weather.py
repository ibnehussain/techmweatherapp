import re
from flask import Blueprint, request, jsonify
from services.weather_service import WeatherService
from db.cities_db import get_all_cities

weather_bp = Blueprint('weather', __name__)
service = WeatherService()

VALID_CITY_RE = re.compile(r'^[a-zA-Z\s\-,\.]+$')


def _validate_params(city: str, units: str):
    if not city:
        return 'City parameter is required', 400
    if not VALID_CITY_RE.match(city):
        return 'Invalid city name', 400
    if units not in ('metric', 'imperial'):
        return 'Units must be metric or imperial', 400
    return None, None


@weather_bp.route('/cities', methods=['GET'])
def list_cities():
    """Return the list of major cities available in the in-memory database."""
    return jsonify({'cities': get_all_cities()}), 200


@weather_bp.route('/weather', methods=['GET'])
def get_current_weather():
    city = request.args.get('city', '').strip()
    units = request.args.get('units', 'metric')

    error, status = _validate_params(city, units)
    if error:
        return jsonify({'error': error}), status

    result, status_code = service.get_current_weather(city, units)
    return jsonify(result), status_code


@weather_bp.route('/forecast', methods=['GET'])
def get_forecast():
    city = request.args.get('city', '').strip()
    units = request.args.get('units', 'metric')

    error, status = _validate_params(city, units)
    if error:
        return jsonify({'error': error}), status

    result, status_code = service.get_forecast(city, units)
    return jsonify(result), status_code
