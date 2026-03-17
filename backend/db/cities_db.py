"""In-memory database of major world cities with stub weather data.

Used as a fallback when no OWM_API_KEY is configured and as a fixture
source for automated tests so the test suite never needs a live API key.
"""

from datetime import datetime, timezone

# ---------------------------------------------------------------------------
# City registry – lat/lon/country kept for future geo-lookup use
# ---------------------------------------------------------------------------

CITIES: list[dict] = [
    {"id": 1,  "name": "London",        "country": "GB", "lat": 51.51,  "lon": -0.13},
    {"id": 2,  "name": "New York",      "country": "US", "lat": 40.71,  "lon": -74.01},
    {"id": 3,  "name": "Tokyo",         "country": "JP", "lat": 35.69,  "lon": 139.69},
    {"id": 4,  "name": "Paris",         "country": "FR", "lat": 48.85,  "lon": 2.35},
    {"id": 5,  "name": "Sydney",        "country": "AU", "lat": -33.87, "lon": 151.21},
    {"id": 6,  "name": "Dubai",         "country": "AE", "lat": 25.20,  "lon": 55.27},
    {"id": 7,  "name": "Singapore",     "country": "SG", "lat": 1.29,   "lon": 103.85},
    {"id": 8,  "name": "Berlin",        "country": "DE", "lat": 52.52,  "lon": 13.41},
    {"id": 9,  "name": "Toronto",       "country": "CA", "lat": 43.70,  "lon": -79.42},
    {"id": 10, "name": "Mumbai",        "country": "IN", "lat": 19.08,  "lon": 72.88},
    {"id": 11, "name": "Cairo",         "country": "EG", "lat": 30.06,  "lon": 31.25},
    {"id": 12, "name": "São Paulo",     "country": "BR", "lat": -23.55, "lon": -46.63},
    {"id": 13, "name": "Mexico City",   "country": "MX", "lat": 19.43,  "lon": -99.13},
    {"id": 14, "name": "Moscow",        "country": "RU", "lat": 55.75,  "lon": 37.62},
    {"id": 15, "name": "Seoul",         "country": "KR", "lat": 37.57,  "lon": 126.98},
    {"id": 16, "name": "Los Angeles",   "country": "US", "lat": 34.05,  "lon": -118.24},
    {"id": 17, "name": "Chicago",       "country": "US", "lat": 41.85,  "lon": -87.65},
    {"id": 18, "name": "Istanbul",      "country": "TR", "lat": 41.01,  "lon": 28.95},
    {"id": 19, "name": "Jakarta",       "country": "ID", "lat": -6.21,  "lon": 106.85},
    {"id": 20, "name": "Bangkok",       "country": "TH", "lat": 13.75,  "lon": 100.52},
]

# ---------------------------------------------------------------------------
# Stub weather snapshots keyed by lower-cased city name
# ---------------------------------------------------------------------------

_STUB_WEATHER: dict[str, dict] = {
    "london":      {"temp": 12, "feels_like": 9,  "condition": "Partly Cloudy", "icon": "02d", "humidity": 78, "wind_speed": 14, "pressure": 1012, "visibility": 10},
    "new york":    {"temp": 8,  "feels_like": 5,  "condition": "Clear Sky",     "icon": "01d", "humidity": 55, "wind_speed": 18, "pressure": 1018, "visibility": 16},
    "tokyo":       {"temp": 16, "feels_like": 14, "condition": "Light Rain",    "icon": "10d", "humidity": 72, "wind_speed": 10, "pressure": 1008, "visibility": 8},
    "paris":       {"temp": 10, "feels_like": 7,  "condition": "Overcast",      "icon": "04d", "humidity": 82, "wind_speed": 12, "pressure": 1005, "visibility": 9},
    "sydney":      {"temp": 22, "feels_like": 21, "condition": "Sunny",         "icon": "01d", "humidity": 60, "wind_speed": 20, "pressure": 1020, "visibility": 20},
    "dubai":       {"temp": 35, "feels_like": 38, "condition": "Clear Sky",     "icon": "01d", "humidity": 40, "wind_speed": 8,  "pressure": 1006, "visibility": 15},
    "singapore":   {"temp": 30, "feels_like": 34, "condition": "Thunderstorm",  "icon": "11d", "humidity": 85, "wind_speed": 11, "pressure": 1010, "visibility": 6},
    "berlin":      {"temp": 6,  "feels_like": 3,  "condition": "Light Snow",    "icon": "13d", "humidity": 88, "wind_speed": 16, "pressure": 1000, "visibility": 5},
    "toronto":     {"temp": -2, "feels_like": -8, "condition": "Heavy Snow",    "icon": "13d", "humidity": 90, "wind_speed": 22, "pressure": 998,  "visibility": 3},
    "mumbai":      {"temp": 33, "feels_like": 36, "condition": "Hazy",          "icon": "50d", "humidity": 75, "wind_speed": 7,  "pressure": 1009, "visibility": 4},
    "cairo":       {"temp": 28, "feels_like": 27, "condition": "Clear Sky",     "icon": "01d", "humidity": 30, "wind_speed": 9,  "pressure": 1014, "visibility": 18},
    "são paulo":   {"temp": 25, "feels_like": 26, "condition": "Scattered Clouds","icon": "03d","humidity": 68,"wind_speed": 6, "pressure": 1015, "visibility": 12},
    "mexico city": {"temp": 18, "feels_like": 17, "condition": "Partly Cloudy", "icon": "02d", "humidity": 55, "wind_speed": 10, "pressure": 1016, "visibility": 14},
    "moscow":      {"temp": -5, "feels_like": -11,"condition": "Blizzard",      "icon": "13d", "humidity": 92, "wind_speed": 25, "pressure": 995,  "visibility": 2},
    "seoul":       {"temp": 4,  "feels_like": 0,  "condition": "Clear Sky",     "icon": "01d", "humidity": 50, "wind_speed": 14, "pressure": 1022, "visibility": 20},
    "los angeles": {"temp": 20, "feels_like": 19, "condition": "Sunny",         "icon": "01d", "humidity": 45, "wind_speed": 8,  "pressure": 1016, "visibility": 20},
    "chicago":     {"temp": 2,  "feels_like": -4, "condition": "Windy",         "icon": "50d", "humidity": 60, "wind_speed": 30, "pressure": 1010, "visibility": 12},
    "istanbul":    {"temp": 14, "feels_like": 12, "condition": "Light Rain",    "icon": "10d", "humidity": 76, "wind_speed": 13, "pressure": 1007, "visibility": 10},
    "jakarta":     {"temp": 31, "feels_like": 35, "condition": "Shower Rain",   "icon": "09d", "humidity": 80, "wind_speed": 9,  "pressure": 1008, "visibility": 7},
    "bangkok":     {"temp": 34, "feels_like": 38, "condition": "Scattered Clouds","icon": "03d","humidity": 70,"wind_speed": 5, "pressure": 1007, "visibility": 10},
}

_STUB_FORECAST: dict[str, list[dict]] = {
    "london":      [
        {"date": "2026-03-17", "high": 14, "low":  9, "condition": "Partly Cloudy",    "icon": "02d"},
        {"date": "2026-03-18", "high": 12, "low":  7, "condition": "Light Rain",        "icon": "10d"},
        {"date": "2026-03-19", "high": 11, "low":  6, "condition": "Overcast",          "icon": "04d"},
        {"date": "2026-03-20", "high": 13, "low":  8, "condition": "Clear Sky",         "icon": "01d"},
        {"date": "2026-03-21", "high": 15, "low": 10, "condition": "Sunny",             "icon": "01d"},
    ],
    "new york":    [
        {"date": "2026-03-17", "high": 10, "low":  4, "condition": "Clear Sky",         "icon": "01d"},
        {"date": "2026-03-18", "high":  8, "low":  2, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-19", "high":  6, "low": -1, "condition": "Light Snow",        "icon": "13d"},
        {"date": "2026-03-20", "high":  9, "low":  3, "condition": "Clear Sky",         "icon": "01d"},
        {"date": "2026-03-21", "high": 12, "low":  5, "condition": "Sunny",             "icon": "01d"},
    ],
    "tokyo":       [
        {"date": "2026-03-17", "high": 18, "low": 12, "condition": "Light Rain",        "icon": "10d"},
        {"date": "2026-03-18", "high": 17, "low": 11, "condition": "Cloudy",            "icon": "04d"},
        {"date": "2026-03-19", "high": 19, "low": 13, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-20", "high": 20, "low": 14, "condition": "Sunny",             "icon": "01d"},
        {"date": "2026-03-21", "high": 21, "low": 15, "condition": "Clear Sky",         "icon": "01d"},
    ],
    "paris":       [
        {"date": "2026-03-17", "high": 11, "low":  6, "condition": "Overcast",          "icon": "04d"},
        {"date": "2026-03-18", "high": 10, "low":  5, "condition": "Light Rain",        "icon": "10d"},
        {"date": "2026-03-19", "high": 12, "low":  7, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-20", "high": 14, "low":  8, "condition": "Sunny",             "icon": "01d"},
        {"date": "2026-03-21", "high": 13, "low":  7, "condition": "Clear Sky",         "icon": "01d"},
    ],
    "sydney":      [
        {"date": "2026-03-17", "high": 24, "low": 18, "condition": "Sunny",             "icon": "01d"},
        {"date": "2026-03-18", "high": 22, "low": 17, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-19", "high": 21, "low": 16, "condition": "Light Rain",        "icon": "10d"},
        {"date": "2026-03-20", "high": 23, "low": 18, "condition": "Clear Sky",         "icon": "01d"},
        {"date": "2026-03-21", "high": 25, "low": 19, "condition": "Sunny",             "icon": "01d"},
    ],
    "dubai":       [
        {"date": "2026-03-17", "high": 37, "low": 28, "condition": "Clear Sky",         "icon": "01d"},
        {"date": "2026-03-18", "high": 36, "low": 27, "condition": "Clear Sky",         "icon": "01d"},
        {"date": "2026-03-19", "high": 38, "low": 29, "condition": "Sunny",             "icon": "01d"},
        {"date": "2026-03-20", "high": 35, "low": 26, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-21", "high": 34, "low": 25, "condition": "Clear Sky",         "icon": "01d"},
    ],
    "singapore":   [
        {"date": "2026-03-17", "high": 32, "low": 26, "condition": "Thunderstorm",      "icon": "11d"},
        {"date": "2026-03-18", "high": 31, "low": 25, "condition": "Shower Rain",       "icon": "09d"},
        {"date": "2026-03-19", "high": 30, "low": 25, "condition": "Scattered Clouds",  "icon": "03d"},
        {"date": "2026-03-20", "high": 32, "low": 26, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-21", "high": 33, "low": 27, "condition": "Sunny",             "icon": "01d"},
    ],
    "berlin":      [
        {"date": "2026-03-17", "high":  8, "low":  2, "condition": "Light Snow",        "icon": "13d"},
        {"date": "2026-03-18", "high":  6, "low":  0, "condition": "Heavy Snow",        "icon": "13d"},
        {"date": "2026-03-19", "high":  5, "low": -1, "condition": "Overcast",          "icon": "04d"},
        {"date": "2026-03-20", "high":  9, "low":  3, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-21", "high": 11, "low":  4, "condition": "Clear Sky",         "icon": "01d"},
    ],
    "toronto":     [
        {"date": "2026-03-17", "high":  0, "low": -6, "condition": "Heavy Snow",        "icon": "13d"},
        {"date": "2026-03-18", "high": -1, "low": -8, "condition": "Blizzard",          "icon": "13d"},
        {"date": "2026-03-19", "high":  2, "low": -4, "condition": "Light Snow",        "icon": "13d"},
        {"date": "2026-03-20", "high":  5, "low": -1, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-21", "high":  8, "low":  1, "condition": "Clear Sky",         "icon": "01d"},
    ],
    "mumbai":      [
        {"date": "2026-03-17", "high": 35, "low": 27, "condition": "Hazy",              "icon": "50d"},
        {"date": "2026-03-18", "high": 34, "low": 26, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-19", "high": 33, "low": 25, "condition": "Clear Sky",         "icon": "01d"},
        {"date": "2026-03-20", "high": 34, "low": 26, "condition": "Sunny",             "icon": "01d"},
        {"date": "2026-03-21", "high": 36, "low": 28, "condition": "Clear Sky",         "icon": "01d"},
    ],
    "cairo":       [
        {"date": "2026-03-17", "high": 30, "low": 20, "condition": "Clear Sky",         "icon": "01d"},
        {"date": "2026-03-18", "high": 29, "low": 19, "condition": "Sunny",             "icon": "01d"},
        {"date": "2026-03-19", "high": 31, "low": 21, "condition": "Clear Sky",         "icon": "01d"},
        {"date": "2026-03-20", "high": 28, "low": 18, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-21", "high": 27, "low": 17, "condition": "Clear Sky",         "icon": "01d"},
    ],
    "são paulo":   [
        {"date": "2026-03-17", "high": 27, "low": 19, "condition": "Scattered Clouds",  "icon": "03d"},
        {"date": "2026-03-18", "high": 26, "low": 18, "condition": "Light Rain",        "icon": "10d"},
        {"date": "2026-03-19", "high": 25, "low": 17, "condition": "Shower Rain",       "icon": "09d"},
        {"date": "2026-03-20", "high": 27, "low": 19, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-21", "high": 28, "low": 20, "condition": "Sunny",             "icon": "01d"},
    ],
    "mexico city": [
        {"date": "2026-03-17", "high": 20, "low": 12, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-18", "high": 19, "low": 11, "condition": "Scattered Clouds",  "icon": "03d"},
        {"date": "2026-03-19", "high": 21, "low": 13, "condition": "Clear Sky",         "icon": "01d"},
        {"date": "2026-03-20", "high": 22, "low": 14, "condition": "Sunny",             "icon": "01d"},
        {"date": "2026-03-21", "high": 20, "low": 12, "condition": "Light Rain",        "icon": "10d"},
    ],
    "moscow":      [
        {"date": "2026-03-17", "high": -3, "low": -9,  "condition": "Blizzard",         "icon": "13d"},
        {"date": "2026-03-18", "high": -5, "low": -12, "condition": "Heavy Snow",       "icon": "13d"},
        {"date": "2026-03-19", "high": -2, "low": -8,  "condition": "Light Snow",       "icon": "13d"},
        {"date": "2026-03-20", "high":  1, "low": -4,  "condition": "Overcast",         "icon": "04d"},
        {"date": "2026-03-21", "high":  3, "low": -2,  "condition": "Partly Cloudy",    "icon": "02d"},
    ],
    "seoul":       [
        {"date": "2026-03-17", "high":  6, "low":  0, "condition": "Clear Sky",         "icon": "01d"},
        {"date": "2026-03-18", "high":  8, "low":  1, "condition": "Sunny",             "icon": "01d"},
        {"date": "2026-03-19", "high":  5, "low": -1, "condition": "Light Rain",        "icon": "10d"},
        {"date": "2026-03-20", "high":  7, "low":  1, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-21", "high": 10, "low":  3, "condition": "Clear Sky",         "icon": "01d"},
    ],
    "los angeles": [
        {"date": "2026-03-17", "high": 22, "low": 14, "condition": "Sunny",             "icon": "01d"},
        {"date": "2026-03-18", "high": 21, "low": 13, "condition": "Clear Sky",         "icon": "01d"},
        {"date": "2026-03-19", "high": 20, "low": 12, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-20", "high": 23, "low": 15, "condition": "Sunny",             "icon": "01d"},
        {"date": "2026-03-21", "high": 24, "low": 16, "condition": "Clear Sky",         "icon": "01d"},
    ],
    "chicago":     [
        {"date": "2026-03-17", "high":  4, "low": -2, "condition": "Windy",             "icon": "50d"},
        {"date": "2026-03-18", "high":  2, "low": -4, "condition": "Light Snow",        "icon": "13d"},
        {"date": "2026-03-19", "high":  6, "low":  0, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-20", "high":  8, "low":  2, "condition": "Clear Sky",         "icon": "01d"},
        {"date": "2026-03-21", "high": 10, "low":  3, "condition": "Sunny",             "icon": "01d"},
    ],
    "istanbul":    [
        {"date": "2026-03-17", "high": 16, "low":  9, "condition": "Light Rain",        "icon": "10d"},
        {"date": "2026-03-18", "high": 14, "low":  8, "condition": "Cloudy",            "icon": "04d"},
        {"date": "2026-03-19", "high": 15, "low":  9, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-20", "high": 17, "low": 10, "condition": "Clear Sky",         "icon": "01d"},
        {"date": "2026-03-21", "high": 18, "low": 11, "condition": "Sunny",             "icon": "01d"},
    ],
    "jakarta":     [
        {"date": "2026-03-17", "high": 33, "low": 26, "condition": "Shower Rain",       "icon": "09d"},
        {"date": "2026-03-18", "high": 32, "low": 25, "condition": "Thunderstorm",      "icon": "11d"},
        {"date": "2026-03-19", "high": 31, "low": 25, "condition": "Scattered Clouds",  "icon": "03d"},
        {"date": "2026-03-20", "high": 32, "low": 26, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-21", "high": 34, "low": 27, "condition": "Sunny",             "icon": "01d"},
    ],
    "bangkok":     [
        {"date": "2026-03-17", "high": 36, "low": 28, "condition": "Scattered Clouds",  "icon": "03d"},
        {"date": "2026-03-18", "high": 35, "low": 27, "condition": "Partly Cloudy",     "icon": "02d"},
        {"date": "2026-03-19", "high": 34, "low": 26, "condition": "Clear Sky",         "icon": "01d"},
        {"date": "2026-03-20", "high": 37, "low": 29, "condition": "Sunny",             "icon": "01d"},
        {"date": "2026-03-21", "high": 36, "low": 28, "condition": "Scattered Clouds",  "icon": "03d"},
    ],
}


# ---------------------------------------------------------------------------
# Public helpers
# ---------------------------------------------------------------------------

def get_all_cities() -> list[dict]:
    """Return the full list of city records (id, name, country, lat, lon)."""
    return list(CITIES)


def find_city(name: str) -> dict | None:
    """Return the city record for *name* (case-insensitive), or None."""
    key = name.strip().lower()
    return next((c for c in CITIES if c["name"].lower() == key), None)


def get_stub_weather(city: str, units: str = "metric") -> dict | None:
    """Return a fully-shaped current-weather payload for *city*, or None."""
    key = city.strip().lower()
    stub = _STUB_WEATHER.get(key)
    if stub is None:
        return None

    city_record = find_city(city) or {}
    wind_unit = "km/h" if units == "metric" else "mph"
    temp_unit = "°C" if units == "metric" else "°F"
    temp = stub["temp"] if units == "metric" else round(stub["temp"] * 9 / 5 + 32)
    feels = stub["feels_like"] if units == "metric" else round(stub["feels_like"] * 9 / 5 + 32)

    return {
        "city": city_record.get("name", city.title()),
        "country": city_record.get("country", ""),
        "current": {
            "temperature": temp,
            "feels_like": feels,
            "condition": stub["condition"],
            "icon": stub["icon"],
            "humidity": stub["humidity"],
            "wind_speed": stub["wind_speed"],
            "pressure": stub["pressure"],
            "visibility": stub["visibility"],
            "temp_unit": temp_unit,
            "wind_unit": wind_unit,
        },
        "units": units,
        "last_updated": datetime.now(timezone.utc).isoformat(),
        "source": "in-memory-db",
    }


def get_stub_forecast(city: str, units: str = "metric") -> dict | None:
    """Return a fully-shaped 5-day forecast payload for *city*, or None."""
    key = city.strip().lower()
    days = _STUB_FORECAST.get(key)
    if days is None:
        return None

    city_record = find_city(city) or {}
    temp_unit = "°C" if units == "metric" else "°F"

    def _convert(val: int) -> int:
        return val if units == "metric" else round(val * 9 / 5 + 32)

    forecast = [
        {
            "date": day["date"],
            "high": _convert(day["high"]),
            "low": _convert(day["low"]),
            "condition": day["condition"],
            "icon": day["icon"],
            "temp_unit": temp_unit,
        }
        for day in days
    ]

    return {
        "city": city_record.get("name", city.title()),
        "country": city_record.get("country", ""),
        "forecast": forecast,
        "units": units,
        "last_updated": datetime.now(timezone.utc).isoformat(),
        "source": "in-memory-db",
    }
