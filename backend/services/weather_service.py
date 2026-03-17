from datetime import datetime, timezone
import requests
from config import Config
from cache.cache_manager import cache_manager
from db.cities_db import get_stub_weather, get_stub_forecast


class WeatherService:
    def __init__(self):
        self.api_key = Config.OWM_API_KEY
        self.base_url = Config.OWM_BASE_URL

    # ------------------------------------------------------------------
    # Public methods
    # ------------------------------------------------------------------

    def get_current_weather(self, city: str, units: str = 'metric'):
        cache_key = f'current:{city.lower()}:{units}'
        cached = cache_manager.get(cache_key)
        if cached:
            return cached, 200

        # Fall back to in-memory DB when no API key is configured
        if not self.api_key:
            data = get_stub_weather(city, units)
            if data:
                cache_manager.set(cache_key, data)
                return data, 200
            return {'error': 'City not found'}, 404

        raw, error = self._fetch('/weather', {'q': city, 'units': units})
        if error:
            return error

        data = self._transform_current(raw, units)
        cache_manager.set(cache_key, data)
        return data, 200

    def get_forecast(self, city: str, units: str = 'metric'):
        cache_key = f'forecast:{city.lower()}:{units}'
        cached = cache_manager.get(cache_key)
        if cached:
            return cached, 200

        # Fall back to in-memory DB when no API key is configured
        if not self.api_key:
            data = get_stub_forecast(city, units)
            if data:
                cache_manager.set(cache_key, data)
                return data, 200
            return {'error': 'City not found'}, 404

        raw, error = self._fetch('/forecast', {'q': city, 'units': units, 'cnt': 40})
        if error:
            return error

        data = self._transform_forecast(raw, units)
        cache_manager.set(cache_key, data)
        return data, 200

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _fetch(self, endpoint: str, params: dict):
        params['appid'] = self.api_key
        try:
            response = requests.get(
                f'{self.base_url}{endpoint}',
                params=params,
                timeout=8,
            )
            if response.status_code == 404:
                return None, ({'error': 'City not found'}, 404)
            if response.status_code == 401:
                return None, ({'error': 'Invalid API key'}, 500)
            response.raise_for_status()
            return response.json(), None
        except requests.Timeout:
            return None, ({'error': 'Weather service timed out'}, 504)
        except requests.RequestException:
            return None, ({'error': 'Failed to reach weather service'}, 502)

    @staticmethod
    def _transform_current(raw: dict, units: str) -> dict:
        wind_unit = 'km/h' if units == 'metric' else 'mph'
        temp_unit = '°C' if units == 'metric' else '°F'
        return {
            'city': raw.get('name', ''),
            'country': raw.get('sys', {}).get('country', ''),
            'current': {
                'temperature': round(raw['main']['temp']),
                'feels_like': round(raw['main']['feels_like']),
                'condition': raw['weather'][0]['description'].title(),
                'icon': raw['weather'][0]['icon'],
                'humidity': raw['main']['humidity'],
                'wind_speed': round(raw['wind']['speed']),
                'pressure': raw['main']['pressure'],
                'visibility': raw.get('visibility', 0) // 1000,
                'temp_unit': temp_unit,
                'wind_unit': wind_unit,
            },
            'units': units,
            'last_updated': datetime.now(timezone.utc).isoformat(),
        }

    @staticmethod
    def _transform_forecast(raw: dict, units: str) -> dict:
        temp_unit = '°C' if units == 'metric' else '°F'
        daily: dict = {}
        for item in raw.get('list', []):
            date = item['dt_txt'][:10]
            if date not in daily:
                daily[date] = {
                    'date': date,
                    'high': item['main']['temp_max'],
                    'low': item['main']['temp_min'],
                    'condition': item['weather'][0]['description'].title(),
                    'icon': item['weather'][0]['icon'],
                    'temp_unit': temp_unit,
                }
            else:
                daily[date]['high'] = max(daily[date]['high'], item['main']['temp_max'])
                daily[date]['low'] = min(daily[date]['low'], item['main']['temp_min'])

        forecast = [
            {**v, 'high': round(v['high']), 'low': round(v['low'])}
            for v in list(daily.values())[:5]
        ]

        return {
            'city': raw['city']['name'],
            'country': raw['city']['country'],
            'forecast': forecast,
            'units': units,
            'last_updated': datetime.now(timezone.utc).isoformat(),
        }
